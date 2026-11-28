"""
Script de auditoría integral de estilo académico, normas APA 7ma edición y reglas gramaticales en español.
Valida tanto el archivo Word (.docx) como el archivo Markdown del perfil seleccionado.
Funciona de manera idéntica en macOS y Windows.

Uso:
    python scripts/audit_style_grammar.py                    # perfil por defecto: sipangpt (TESIS.md + .docx)
    python scripts/audit_style_grammar.py --perfil plan_eeg  # Plan de Tesis EEG/SSVEP (UNI)

Perfil plan_eeg:
    - Las citas numéricas [n] se reportan como ADVERTENCIA (el plan usa estilo numérico
      hasta que se defina la norma de citación de la UNI).
    - Se listan los marcadores pendientes [[Pnn: ...]] y [Redacción correspondiente a ...].
    - Se verifica que el .docx contenga exactamente los mismos marcadores que el .md (espejo).
"""

import argparse
import re
import sys
from pathlib import Path

# Permitir imports relativos al ejecutar como script independiente
sys.path.insert(0, str(Path(__file__).resolve().parent))
from platform_utils import get_workspace_path, PERFILES

try:
    import docx
except ImportError:
    print("Error: python-docx no está instalado. Ejecute: pip install -r requirements.txt")
    sys.exit(1)

NOTA_RE = re.compile(r"\[\[(P\d+):\s*([^\]]*)\]\]")
VACIO_RE = re.compile(r"\[Redacción correspondiente a ([^\]]*)\]")


def audit_text_content(title: str, text: str, perfil: str = "sipangpt") -> tuple[list[str], list[str]]:
    """Audita una cadena de texto. Retorna (errores, advertencias)."""
    issues, warnings = [], []

    # 1. Coma de Oxford en español (coma antes de conjunción copulativa 'y' o 'e')
    oxford = re.findall(r"[,\s]*,\s+[ye]\b", text)
    if oxford:
        issues.append(f"Comas de Oxford detectadas ({len(oxford)}): {oxford[:5]}")

    # 2. Guiones largos o em-dashes (—)
    emdashes = re.findall(r"—", text)
    if emdashes:
        issues.append(f"Guiones largos em-dash (—) detectados ({len(emdashes)})")

    # 3. Citas numéricas entre corchetes ([1], [2], [1, 5], etc.)
    brackets = re.findall(r"(?<!`)(?:\[\d+(?:,\s*\d+)*\])(?!`)", text)
    if brackets:
        msg = f"Citas numéricas entre corchetes detectadas ({len(brackets)}): {brackets[:5]}"
        (warnings if perfil == "plan_eeg" else issues).append(msg)

    # 4. Marcadores residuales de borrador no permitidos en producción
    draft_markers = re.findall(r"\b(?:PENDIENTE|BORRADOR)\b", text)
    if draft_markers:
        issues.append(f"Marcadores de borrador detectados ({len(draft_markers)}): {draft_markers[:5]}")

    return issues, warnings


def docx_text(docx_path: Path) -> str:
    doc = docx.Document(str(docx_path))
    full_text = "\n".join(p.text for p in doc.paragraphs)
    table_texts = [cell.text for t in doc.tables for row in t.rows for cell in row.cells]
    return full_text + "\n" + "\n".join(table_texts)


def reportar(nombre: str, issues: list[str], warnings: list[str]) -> bool:
    for w in warnings:
        print(f"  ADVERTENCIA: {w}")
    if issues:
        print(f"  FALLOS DETECTADOS EN {nombre}:")
        for issue in issues:
            print(f"    - {issue}")
        return False
    print(f"  CORRECTO: Documento {nombre} limpio (0 comas Oxford, 0 em-dashes"
          f"{'' if warnings else ', 0 citas numéricas'}).")
    return True


def audit_file(path: Path, kind: str, perfil: str) -> tuple[bool, str]:
    print(f"\n[AUDIT {kind}] Analizando {path.name}...")
    if not path.exists():
        print(f"  Error: No existe el archivo {path}")
        return False, ""
    if kind == "DOCX":
        text = docx_text(path)
    else:
        text = path.read_text(encoding="utf-8")
        text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # comentarios de autoría
    issues, warnings = audit_text_content(kind, text, perfil)
    return reportar(kind, issues, warnings), text


def listar_pendientes(md_text: str, docx_text_: str) -> bool:
    notas = NOTA_RE.findall(md_text)
    vacios = VACIO_RE.findall(md_text)
    print(f"\n[PENDIENTES] {len(notas)} notas de autores y {len(vacios)} secciones vacías:")
    for pid, txt in notas:
        print(f"    {pid}: {txt.strip()}")
    for v in vacios:
        print(f"    VACÍO: {v.strip()}")

    espejo_ok = (sorted(NOTA_RE.findall(docx_text_)) == sorted(notas)
                 and sorted(VACIO_RE.findall(docx_text_)) == sorted(vacios))
    if espejo_ok:
        print("  ESPEJO: el .docx contiene exactamente los mismos marcadores que el .md.")
    else:
        print("  ESPEJO DESINCRONIZADO: ejecute python scripts/build_plan_tesis_docx.py")
    return espejo_ok


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--perfil", choices=sorted(PERFILES), default="sipangpt")
    args = parser.parse_args()

    docx_name, md_name = PERFILES[args.perfil]
    ok_docx, dtext = audit_file(get_workspace_path(docx_name), "DOCX", args.perfil)
    ok_md, mtext = audit_file(get_workspace_path(md_name), "MARKDOWN", args.perfil)

    ok_espejo = True
    if args.perfil == "plan_eeg" and dtext and mtext:
        ok_espejo = listar_pendientes(mtext, dtext)

    if ok_docx and ok_md and ok_espejo:
        print("\n[AUDITORIA EXITOSA] Ambos documentos cumplen estrictamente con todas las directivas.")
        sys.exit(0)
    print("\n[AUDITORIA CON OBSERVACIONES] Corrija los errores reportados antes de confirmar cambios.")
    sys.exit(1)


if __name__ == "__main__":
    main()
