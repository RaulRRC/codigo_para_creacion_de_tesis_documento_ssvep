"""
Genera plan_tesis_eeg/PLAN_TESIS_EEG_SSVEP.docx a partir de plan_tesis_eeg/PLAN_TESIS.md.

El Markdown es la fuente única de verdad del Plan de Tesis (EEG/SSVEP, UNI). Este script
reconstruye el .docx completo en cada ejecución, de modo que la sincronía espejo .md <-> .docx
queda garantizada por construcción. Rellenar siempre en el .md y volver a ejecutar:

    python scripts/build_plan_tesis_docx.py

Sintaxis soportada en PLAN_TESIS.md:
    # / ## / ### / ####          Heading 1..4 (Heading 1 inicia en página nueva)
    **Subtítulo**               (línea sola) subtítulo en negrita fuera de la Tabla de contenido
    - item                      viñeta; líneas siguientes con 2 espacios = continuación (salto de línea)
    **negrita**, *cursiva*      formato en línea
    [[Pnn: ...]]                nota pendiente de los autores (resaltada en amarillo)
    [Redacción correspondiente a ...]  sección vacía (resaltada en gris)
    ::: portada / ::: indice / ::: referencias / ::: ecuacion ... :::   bloques especiales
                                (ecuacion: centrada, texto Unicode sin LaTeX, "log2" con subíndice)
    {{LOGO}}                    logo institucional (plan_tesis_eeg/figures/logo_uni.png)
"""

import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from platform_utils import get_workspace_path, PLAN_DOCX_NAME, PLAN_MARKDOWN_NAME  # noqa: E402

try:
    import docx
    from docx.enum.section import WD_SECTION
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_COLOR_INDEX
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    print("Error: python-docx no está instalado. Ejecute: pip install -r requirements.txt")
    sys.exit(1)

FONT = "Times New Roman"
ANCHO_UTIL_DXA = 8504  # 15,0 cm (A4 con márgenes 3,5 / 2,5 cm)
LOGO_PATH = get_workspace_path("plan_tesis_eeg/figures/logo_uni.png")

INLINE_RE = re.compile(
    r"(\[\[P\d+:[^\]]*\]\]"            # nota pendiente
    r"|\[Redacción correspondiente a [^\]]*\]"  # sección vacía
    r"|\*\*[^*]+\*\*"                   # negrita
    r"|\*[^*]+\*)"                      # cursiva
)


# ---------------------------------------------------------------- formato base
def configurar_documento(doc):
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.top_margin = s.bottom_margin = s.right_margin = Cm(2.5)
    s.left_margin = Cm(3.5)

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.element.rPr.rFonts.set(docx.oxml.ns.qn("w:eastAsia"), FONT)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)

    specs = {
        "Heading 1": (14, True, False, 18, 6),
        "Heading 2": (12, True, False, 12, 4),
        "Heading 3": (12, True, True, 6, 2),
        "Heading 4": (12, True, False, 6, 2),
    }
    for name, (size, bold, italic, before, after) in specs.items():
        st = doc.styles[name]
        st.font.name = FONT
        st.font.size = Pt(size)
        st.font.bold = bold
        st.font.italic = italic
        st.font.color.rgb = RGBColor(0, 0, 0)
        for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
            st.element.rPr.rFonts.attrib.pop(docx.oxml.ns.qn(attr), None)
        pf = st.paragraph_format
        pf.space_before, pf.space_after = Pt(before), Pt(after)
        pf.keep_with_next = True
        pf.line_spacing = 1.5
    doc.styles["Heading 1"].paragraph_format.page_break_before = True

    for st_name in ("List Bullet",):
        st = doc.styles[st_name]
        st.font.name = FONT
        st.font.size = Pt(12)

    ns_w = nsdecls("w")
    for sid, name, left in (("TOC1", "toc 1", 0), ("TOC2", "toc 2", 240),
                            ("TOC3", "toc 3", 480), ("TOC4", "toc 4", 720)):
        doc.styles.element.append(parse_xml(f"""
        <w:style {ns_w} w:type="paragraph" w:styleId="{sid}">
          <w:name w:val="{name}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/>
          <w:uiPriority w:val="39"/><w:unhideWhenUsed/>
          <w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{ANCHO_UTIL_DXA}"/></w:tabs>
            <w:spacing w:before="0" w:after="40" w:line="276" w:lineRule="auto"/>
            <w:ind w:left="{left}"/></w:pPr>
          <w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/><w:sz w:val="24"/></w:rPr>
        </w:style>"""))

    # updateFields antes de <w:compat> (orden del esquema CT_Settings) y modo de
    # compatibilidad Word 2013+ (evita "Modo de compatibilidad" al abrir el archivo)
    qn = docx.oxml.ns.qn
    settings = doc.settings.element
    compat = settings.find(qn("w:compat"))
    update = parse_xml(f'<w:updateFields {ns_w} w:val="true"/>')
    if compat is None:
        settings.append(update)
    else:
        compat.addprevious(update)
        for cs in compat.findall(qn("w:compatSetting")):
            if cs.get(qn("w:name")) == "compatibilityMode":
                cs.set(qn("w:val"), "15")


# ---------------------------------------------------------------- utilidades
def add_runs(par, text, base_bold=False, base_italic=False):
    for chunk in INLINE_RE.split(text):
        if not chunk:
            continue
        bold, italic, highlight = base_bold, base_italic, None
        if chunk.startswith("[[P"):
            bold, highlight = True, WD_COLOR_INDEX.YELLOW
        elif chunk.startswith("[Redacción correspondiente a"):
            highlight = WD_COLOR_INDEX.GRAY_25
        elif chunk.startswith("**") and chunk.endswith("**"):
            chunk, bold = chunk[2:-2], True
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            chunk, italic = chunk[1:-1], True
        run = par.add_run(chunk)
        run.font.name = FONT
        run.bold = bold or None
        run.italic = italic or None
        if highlight is not None:
            run.font.highlight_color = highlight
    return par


def nivel_indice(linea):
    if re.match(r"^(CAP[IÍ]TULO|REFERENCIAS|ANEXOS)", linea):
        return 1
    m = re.match(r"^(\d+(?:\.\d+)*)\s", linea)
    return min(m.group(1).count(".") + 1, 4) if m else 1


def build_toc(doc, lineas):
    """Campo TOC nativo con entradas en caché tomadas del índice literal del PDF."""
    ns_w = nsdecls("w")
    instr = ' TOC \\o "1-4" \\h \\z \\u '
    xml = [f'<w:sdt {ns_w}><w:sdtPr><w:docPartObj><w:docPartGallery w:val="Table of Contents"/>'
           '<w:docPartUnique/></w:docPartObj></w:sdtPr><w:sdtContent>']
    for i, linea in enumerate(lineas):
        nivel = nivel_indice(linea)
        b = "<w:b/>" if nivel == 1 else ""
        begin = ""
        if i == 0:
            begin = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                     f'<w:r><w:instrText xml:space="preserve">{instr}</w:instrText></w:r>'
                     '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        texto = linea.replace("&", "&amp;").replace("<", "&lt;")
        xml.append(f'<w:p><w:pPr><w:pStyle w:val="TOC{nivel}"/></w:pPr>{begin}'
                   f'<w:r><w:rPr>{b}</w:rPr><w:t xml:space="preserve">{texto}</w:t></w:r>'
                   '<w:r><w:tab/></w:r></w:p>')
    xml.append('<w:p><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:sdtContent></w:sdt>')
    # Insertar antes del <w:sectPr> final del cuerpo (append lo dejaría fuera de la sección)
    ancla = doc.add_paragraph()
    ancla._p.addprevious(parse_xml("".join(xml)))
    ancla._p.getparent().remove(ancla._p)


def add_page_field(section):
    section.footer.is_linked_to_previous = False
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    ns_w = nsdecls("w")
    rpr = f'<w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/><w:sz w:val="24"/></w:rPr>'
    for frag in ('<w:fldChar w:fldCharType="begin"/>',
                 '<w:instrText xml:space="preserve"> PAGE </w:instrText>',
                 '<w:fldChar w:fldCharType="separate"/>', '<w:t>1</w:t>',
                 '<w:fldChar w:fldCharType="end"/>'):
        p._p.append(parse_xml(f"<w:r {ns_w}>{rpr}{frag}</w:r>"))
    section._sectPr.append(parse_xml(f'<w:pgNumType {ns_w} w:fmt="decimal" w:start="1"/>'))


# ---------------------------------------------------------------- bloques
def render_portada(doc, lineas):
    for i, linea in enumerate(lineas):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(6)
        if linea == "{{LOGO}}":
            if LOGO_PATH.exists():
                p.add_run().add_picture(str(LOGO_PATH), width=Cm(5.0))
            continue
        tamaño = 20 if i < 2 else 14
        add_runs(p, linea, base_bold=True)
        for r in p.runs:
            r.font.size = Pt(tamaño if i < 3 or linea.startswith("*") else 12)
    doc.add_section(WD_SECTION.NEW_PAGE)


def render_referencias(doc, lineas):
    for linea in lineas:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(1.27)
        p.paragraph_format.first_line_indent = Cm(-1.27)
        add_runs(p, linea)


def render_ecuacion(doc, lineas):
    """Ecuación centrada en texto Unicode (sin LaTeX); 'log2' se muestra con subíndice."""
    for linea in lineas:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(6)
        for i, trozo in enumerate(linea.split("log2")):
            if i:
                r = p.add_run("log")
                r.font.name = FONT
                sub = p.add_run("2")
                sub.font.name = FONT
                sub.font.subscript = True
            if trozo:
                p.add_run(trozo).font.name = FONT


def flush_parrafo(doc, buffer):
    if buffer:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        add_runs(p, " ".join(buffer))
        buffer.clear()


def build(md_path: Path, out_path: Path):
    texto = re.sub(r"<!--.*?-->", "", md_path.read_text(encoding="utf-8"), flags=re.S)
    doc = docx.Document()
    configurar_documento(doc)
    # Eliminar párrafo vacío inicial de la plantilla
    for p in list(doc.paragraphs):
        p._p.getparent().remove(p._p)

    lineas = texto.splitlines()
    i, buffer, bullet = 0, [], None
    while i < len(lineas):
        raw = lineas[i]
        linea = raw.strip()

        if linea.startswith("::: "):
            flush_parrafo(doc, buffer)
            bullet = None
            tipo, bloque = linea[4:].strip(), []
            i += 1
            while lineas[i].strip() != ":::":
                if lineas[i].strip():
                    bloque.append(lineas[i].strip())
                i += 1
            {"portada": render_portada, "indice": build_toc,
             "referencias": render_referencias, "ecuacion": render_ecuacion}[tipo](doc, bloque)
            i += 1
            continue

        if not linea:
            flush_parrafo(doc, buffer)
            bullet = None
        elif m := re.match(r"^(#{1,4})\s+(.*)$", linea):
            flush_parrafo(doc, buffer)
            bullet = None
            add_runs(doc.add_paragraph(style=f"Heading {len(m.group(1))}"), m.group(2))
        elif linea.startswith("- "):
            flush_parrafo(doc, buffer)
            bullet = doc.add_paragraph(style="List Bullet")
            bullet.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_runs(bullet, linea[2:])
        elif bullet is not None and raw.startswith("  "):
            # Con salto de línea manual, el justificado estira la primera línea: alinear a la izquierda
            bullet.alignment = WD_ALIGN_PARAGRAPH.LEFT
            bullet.add_run().add_break()
            add_runs(bullet, linea)
        elif re.fullmatch(r"\*\*[^*]+\*\*", linea):
            flush_parrafo(doc, buffer)
            p = doc.add_paragraph()
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            add_runs(p, linea)
        else:
            bullet = None
            buffer.append(linea)
        i += 1
    flush_parrafo(doc, buffer)

    add_page_field(doc.sections[-1])
    doc.save(str(out_path))


def main():
    md_path = get_workspace_path(PLAN_MARKDOWN_NAME)
    out_path = get_workspace_path(PLAN_DOCX_NAME)
    lock = out_path.with_name("~$" + out_path.name[2:])
    if lock.exists() or out_path.with_name("~$" + out_path.name).exists():
        print(f"[BLOQUEO] Cierre Word: existe un archivo temporal de bloqueo junto a {out_path.name}")
        sys.exit(1)
    if out_path.exists():
        backup = out_path.with_suffix(".backup.docx")
        shutil.copy2(out_path, backup)
        print(f"[BACKUP] {backup}")
    try:
        build(md_path, out_path)
    except PermissionError:
        print(f"[WinError 32] {out_path.name} está abierto en Word. Ciérrelo y reintente.")
        sys.exit(1)
    print(f"[OK] Plan de tesis generado: {out_path}")
    print("     Al abrir en Word: Ctrl + E -> F9 para actualizar la Tabla de contenido.")


if __name__ == "__main__":
    main()
