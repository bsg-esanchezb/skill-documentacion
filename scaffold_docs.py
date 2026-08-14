#!/usr/bin/env python3
"""
Genera la estructura de documentación estándar para desarrollos de IA.

Es idempotente: nunca sobrescribe un archivo existente salvo que se indique
--force. Pensado para ejecutarse tanto en repositorios nuevos como sobre
repositorios ya en producción, donde lo normal es que parte de la documentación
ya exista.

Casos:
    mono        Repositorio con un único proyecto (docs/01..09 en la raíz).
    raiz        Raíz de un repositorio multiproyecto (README + docs transversales).
    proyecto    Un proyecto dentro de un repositorio multiproyecto.
    satelite    Componente menor que orbita un proyecto núcleo (sólo README).
    compartido  Componente reutilizado por varios proyectos (sólo README).

Ejemplos:
    python scaffold_docs.py --caso mono --ruta . --proyecto "asistente-comercial"
    python scaffold_docs.py --caso raiz --ruta . --repo "plataforma-ia"
    python scaffold_docs.py --caso proyecto --ruta ./proyectos/clasificador \
        --proyecto "clasificador-solicitudes"
    python scaffold_docs.py --caso satelite --ruta ./workers/transcriptor \
        --proyecto "transcriptor" --nucleo "../../"
    python scaffold_docs.py --caso compartido --ruta ./shared/llm_client \
        --proyecto "llm-client"
"""

from __future__ import annotations

import argparse
import datetime as _dt
import shutil
import sys
from pathlib import Path

PLANTILLAS = Path(__file__).resolve().parent.parent / "assets" / "plantillas"

DOCS_PROYECTO = [
    "01_contexto_funcional.md",
    "02_arquitectura.md",
    "03_instalacion_configuracion.md",
    "04_uso_operacion.md",
    "05_integraciones.md",
    "06_componente_ia.md",
    "07_pruebas.md",
    "08_mantenimiento.md",
    "09_seguridad_riesgos.md",
]


class Resultado:
    """Acumula el resultado de la generación para el reporte final."""

    def __init__(self) -> None:
        self.creados: list[str] = []
        self.omitidos: list[str] = []
        self.sobrescritos: list[str] = []


def _sustituir(texto: str, valores: dict[str, str]) -> str:
    for clave, valor in valores.items():
        texto = texto.replace("{{" + clave + "}}", valor)
    return texto


def escribir(
    origen: Path,
    destino: Path,
    valores: dict[str, str],
    res: Resultado,
    force: bool,
    dry_run: bool,
) -> None:
    """Copia una plantilla sustituyendo marcadores, sin pisar lo existente."""
    if destino.exists() and not force:
        res.omitidos.append(str(destino))
        return

    contenido = _sustituir(origen.read_text(encoding="utf-8"), valores)

    if dry_run:
        (res.sobrescritos if destino.exists() else res.creados).append(str(destino))
        return

    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists():
        respaldo = destino.with_suffix(destino.suffix + ".bak")
        shutil.copy2(destino, respaldo)
        res.sobrescritos.append(f"{destino} (respaldo en {respaldo.name})")
    else:
        res.creados.append(str(destino))
    destino.write_text(contenido, encoding="utf-8")


def generar_proyecto(
    ruta: Path, valores: dict[str, str], res: Resultado, force: bool, dry_run: bool
) -> None:
    base = PLANTILLAS / "proyecto"
    for nombre in ("README.md", "CHANGELOG.md", "CONTRIBUTING.md"):
        escribir(base / nombre, ruta / nombre, valores, res, force, dry_run)
    for doc in DOCS_PROYECTO:
        escribir(base / "docs" / doc, ruta / "docs" / doc, valores, res, force, dry_run)
    escribir(
        PLANTILLAS / "env.example.md", ruta / ".env.example", valores, res, force, dry_run
    )


def generar_raiz(
    ruta: Path, valores: dict[str, str], res: Resultado, force: bool, dry_run: bool
) -> None:
    base = PLANTILLAS / "raiz_multiproyecto"
    escribir(base / "README.md", ruta / "README.md", valores, res, force, dry_run)
    escribir(
        PLANTILLAS / "proyecto" / "CHANGELOG.md",
        ruta / "CHANGELOG.md",
        valores,
        res,
        force,
        dry_run,
    )
    escribir(
        PLANTILLAS / "proyecto" / "CONTRIBUTING.md",
        ruta / "CONTRIBUTING.md",
        valores,
        res,
        force,
        dry_run,
    )
    for doc in (
        "arquitectura_general.md",
        "integraciones_generales.md",
        "lineamientos_repositorio.md",
    ):
        escribir(base / "docs" / doc, ruta / "docs" / doc, valores, res, force, dry_run)


def generar_satelite(
    ruta: Path, valores: dict[str, str], res: Resultado, force: bool, dry_run: bool
) -> None:
    escribir(
        PLANTILLAS / "satelite_README.md", ruta / "README.md", valores, res, force, dry_run
    )


def generar_compartido(
    ruta: Path, valores: dict[str, str], res: Resultado, force: bool, dry_run: bool
) -> None:
    escribir(
        PLANTILLAS / "componente_compartido" / "README.md",
        ruta / "README.md",
        valores,
        res,
        force,
        dry_run,
    )


def generar_pr_template(
    ruta: Path, valores: dict[str, str], res: Resultado, force: bool, dry_run: bool
) -> None:
    escribir(
        PLANTILLAS / "github" / "pull_request_template.md",
        ruta / ".github" / "pull_request_template.md",
        valores,
        res,
        force,
        dry_run,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Genera la estructura de documentación estándar de IA.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--caso",
        required=True,
        choices=["mono", "raiz", "proyecto", "satelite", "compartido"],
    )
    parser.add_argument("--ruta", required=True, help="Directorio destino.")
    parser.add_argument("--proyecto", default="Nombre del proyecto")
    parser.add_argument("--repo", default="Nombre del repositorio")
    parser.add_argument(
        "--nucleo",
        default="../",
        help="Ruta relativa al proyecto núcleo (sólo para --caso satelite).",
    )
    parser.add_argument(
        "--sin-pr-template",
        action="store_true",
        help="No generar .github/pull_request_template.md",
    )
    parser.add_argument("--force", action="store_true", help="Sobrescribe (con respaldo .bak).")
    parser.add_argument("--dry-run", action="store_true", help="Muestra sin escribir.")
    args = parser.parse_args()

    ruta = Path(args.ruta).resolve()
    if not PLANTILLAS.exists():
        print(f"ERROR: no se encontraron las plantillas en {PLANTILLAS}", file=sys.stderr)
        return 1

    valores = {
        "PROYECTO": args.proyecto,
        "REPO": args.repo,
        "FECHA": _dt.date.today().isoformat(),
        "NUCLEO": args.nucleo if args.nucleo.endswith("/") else args.nucleo + "/",
    }

    res = Resultado()
    if args.caso in ("mono", "proyecto"):
        generar_proyecto(ruta, valores, res, args.force, args.dry_run)
    elif args.caso == "raiz":
        generar_raiz(ruta, valores, res, args.force, args.dry_run)
    elif args.caso == "satelite":
        generar_satelite(ruta, valores, res, args.force, args.dry_run)
    elif args.caso == "compartido":
        generar_compartido(ruta, valores, res, args.force, args.dry_run)

    if args.caso in ("mono", "raiz") and not args.sin_pr_template:
        generar_pr_template(ruta, valores, res, args.force, args.dry_run)

    prefijo = "[dry-run] " if args.dry_run else ""
    print(f"{prefijo}Caso: {args.caso} — destino: {ruta}\n")
    for titulo, items in (
        ("Creados", res.creados),
        ("Sobrescritos", res.sobrescritos),
        ("Omitidos (ya existían)", res.omitidos),
    ):
        if items:
            print(f"{titulo} ({len(items)}):")
            for item in items:
                print(f"  - {item}")
            print()

    if res.omitidos:
        print(
            "Los archivos existentes no se tocaron. Revísalos contra el contenido mínimo\n"
            "de references/contenido_minimo.md y complétalos en lugar de reemplazarlos."
        )
    print(
        "\nSiguiente paso: rellenar las plantillas con evidencia del código y borrar los\n"
        "comentarios <!-- --> conforme se completen. Lo que no se pueda verificar se marca\n"
        "como: > ⚠️ PENDIENTE: <qué falta> — responsable: <quién>"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
