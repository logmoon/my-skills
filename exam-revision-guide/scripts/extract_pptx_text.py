import sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

path = sys.argv[1]
prs = Presentation(path)
print(f"=== {path} === ({len(prs.slides)} slides)")
flagged = []
for i, slide in enumerate(prs.slides, 1):
    texts = []
    visual_shapes = 0
    for shape in slide.shapes:
        if shape.has_text_frame:
            t = shape.text_frame.text.strip()
            if t:
                texts.append(t)
        if shape.has_table:
            for row in shape.table.rows:
                texts.append(" | ".join(c.text.strip() for c in row.cells))
        if shape.shape_type in (MSO_SHAPE_TYPE.PICTURE, MSO_SHAPE_TYPE.DIAGRAM):
            visual_shapes += 1
        elif shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            visual_shapes += 1  # grouped shapes are usually hand-built diagrams
    notes = ""
    if slide.has_notes_slide:
        nt = slide.notes_slide.notes_text_frame.text.strip()
        if nt:
            notes = f" [NOTES: {nt}]"
    content = " // ".join(texts)
    text_len = len(content)
    flag = ""
    if visual_shapes > 0 and text_len < 40:
        flag = f"  [[FLAG: {visual_shapes} image/diagram shape(s), only {text_len} chars of text, likely diagram-only slide; content may be invisible to this extractor]]"
        flagged.append(i)
    print(f"-- Slide {i}: {content}{notes}{flag}")

if flagged:
    print(f"\n>>> {len(flagged)} slide(s) flagged as likely diagram-only: {flagged}")
    print(">>> Tell the user these slides exist and weren't captured by text extraction; don't silently skip them.")
