"""Generate the eight-slide Experiment 10 Complaint Intelligence deck.

Requires python-pptx and Pillow in the active Python environment.
Run from the repository root:
    python docs/build_exp10_presentation.py
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUTPUT = DOCS / "EXP10_COMPLAINT_INTELLIGENCE_UPDATED.pptx"
ANALYZER_IMAGE = DOCS / "exp10-analyzer-output.png"
ANALYTICS_IMAGE = DOCS / "exp10-analytics-charts.png"

SLIDE_W = 13.333
SLIDE_H = 7.5

NAVY = "14283D"
NAVY_2 = "203D54"
BLUE = "2B5F83"
TEAL = "2A7F83"
CYAN = "7BC8D4"
INK = "1F3040"
MUTED = "617587"
PAPER = "F1F5F8"
WHITE = "FFFFFF"
PALE_BLUE = "E4EEF5"
PALE_TEAL = "E1F0EF"
PALE_GOLD = "F6EDD9"
GOLD = "BA8129"
CORAL = "C75E4C"
PALE_CORAL = "F8E8E4"
LINE = "D5E0E8"


def rgb(hex_color: str) -> RGBColor:
    return RGBColor.from_string(hex_color)


def set_background(slide, color: str) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(color)


def add_shape(slide, shape_type, x, y, w, h, fill, line=None):
    shape = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    shape.line.fill.background() if line is None else None
    if line is not None:
        shape.line.color.rgb = rgb(line)
        shape.line.width = Pt(1)
    return shape


def add_text(
    slide,
    text,
    x,
    y,
    w,
    h,
    size=16,
    color=INK,
    bold=False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    font="Aptos",
    margin=0.03,
):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(margin)
    frame.margin_right = Inches(margin)
    frame.margin_top = Inches(margin)
    frame.margin_bottom = Inches(margin)
    frame.vertical_anchor = valign
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    paragraph.space_after = Pt(0)
    paragraph.space_before = Pt(0)
    paragraph.line_spacing = 1.0
    run = paragraph.add_run()
    run.text = text
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = rgb(color)
    return box


def add_rich_lines(slide, lines, x, y, w, line_h, size=14, color=INK):
    for index, line in enumerate(lines):
        add_text(slide, line, x, y + index * line_h, w, line_h, size=size, color=color)


def add_card(slide, x, y, w, h, fill=WHITE, line=LINE, rounded=True):
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    card = add_shape(slide, kind, x, y, w, h, fill, line)
    if rounded:
        try:
            card.adjustments[0] = 0.12
        except (IndexError, ValueError):
            pass
    return card


def add_kicker(slide, text, x, y, w=5, color=TEAL):
    add_text(slide, text.upper(), x, y, w, 0.25, size=9, color=color, bold=True)


def add_footer(slide, number, dark=False):
    color = "B7C9D7" if dark else MUTED
    add_text(
        slide,
        "COMPLAINT INTELLIGENCE  |  EXPERIMENT 10",
        0.62,
        7.12,
        7.2,
        0.18,
        size=8,
        color=color,
        bold=True,
    )
    add_text(slide, f"{number:02d} / 08", 11.95, 7.12, 0.75, 0.18, size=8, color=color, align=PP_ALIGN.RIGHT)


def content_slide(prs, number, kicker, title, subtitle=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, PAPER)
    add_kicker(slide, kicker, 0.65, 0.38)
    add_text(slide, title, 0.65, 0.72, 12.05, 0.55, size=27, color=NAVY, bold=True)
    if subtitle:
        add_text(slide, subtitle, 0.67, 1.31, 11.8, 0.35, size=12, color=MUTED)
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.65, 1.77, 0.68, 0.045, TEAL)
    add_footer(slide, number)
    return slide


def add_metric_card(slide, x, y, w, h, label, value, accent=BLUE, fill=WHITE):
    add_card(slide, x, y, w, h, fill=fill)
    add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, 0.06, h, accent)
    add_text(slide, label.upper(), x + 0.22, y + 0.16, w - 0.38, 0.22, size=9, color=MUTED, bold=True)
    add_text(slide, value, x + 0.22, y + 0.48, w - 0.38, h - 0.56, size=22, color=NAVY, bold=True)


def add_bullet(slide, text, x, y, w, size=13, color=INK, dot=TEAL, h=0.44):
    add_shape(slide, MSO_SHAPE.OVAL, x, y + 0.105, 0.09, 0.09, dot)
    add_text(slide, text, x + 0.2, y, w - 0.2, h, size=size, color=color)


def add_arrow_line(slide, x1, y1, x2, y2, color="87A0B3", width=1.8):
    line = slide.shapes.add_connector(
        1, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    line.line.color.rgb = rgb(color)
    line.line.width = Pt(width)
    return line


def add_node(slide, x, y, w, h, title, detail, fill=WHITE, accent=TEAL):
    add_card(slide, x, y, w, h, fill=fill)
    add_shape(slide, MSO_SHAPE.RECTANGLE, x, y, 0.06, h, accent)
    add_text(slide, title, x + 0.18, y + 0.13, w - 0.32, 0.28, size=14, color=NAVY, bold=True)
    add_text(slide, detail, x + 0.18, y + 0.47, w - 0.32, h - 0.54, size=10, color=MUTED)


def add_table(slide, rows, x, y, w, h, column_widths, header_fill=NAVY):
    table_shape = slide.shapes.add_table(
        len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h)
    )
    table = table_shape.table
    for index, column_width in enumerate(column_widths):
        table.columns[index].width = Inches(column_width)
    for row_index, row_values in enumerate(rows):
        row = table.rows[row_index]
        for col_index, value in enumerate(row_values):
            cell = row.cells[col_index]
            cell.text = str(value)
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.05)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.02)
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(header_fill if row_index == 0 else (WHITE if row_index % 2 else PALE_BLUE))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            for paragraph in cell.text_frame.paragraphs:
                paragraph.alignment = PP_ALIGN.LEFT if col_index == 0 else PP_ALIGN.CENTER
                for run in paragraph.runs:
                    run.font.name = "Aptos"
                    run.font.size = Pt(9 if row_index == 0 else 10)
                    run.font.bold = row_index == 0 or col_index == 0
                    run.font.color.rgb = rgb(WHITE if row_index == 0 else INK)
    return table_shape


def build_deck():
    if not ANALYZER_IMAGE.exists() or not ANALYTICS_IMAGE.exists():
        raise FileNotFoundError("Required demo screenshots are missing from docs/.")

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = "Complaint Intelligence | Experiment 10"
    prs.core_properties.subject = "NLP mini-project implementation, presentation, and demonstration"
    prs.core_properties.author = "Harshal Vasudev Barhate"
    prs.core_properties.keywords = "NLP, complaint classification, TF-IDF, Linear SVM"

    # Slide 1: Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, NAVY)
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0, 0, 0.18, SLIDE_H, TEAL)
    add_shape(slide, MSO_SHAPE.RECTANGLE, 9.65, 0, 3.68, SLIDE_H, NAVY_2)
    add_shape(slide, MSO_SHAPE.OVAL, 10.55, 0.92, 1.75, 1.75, TEAL)
    add_shape(slide, MSO_SHAPE.OVAL, 11.62, 1.62, 0.82, 0.82, CYAN)
    add_text(slide, "EXPERIMENT 10  |  IMPLEMENTATION, PPT & DEMONSTRATION", 0.82, 0.72, 8.3, 0.28, size=10, color=CYAN, bold=True)
    add_text(slide, "Complaint\nIntelligence", 0.82, 1.52, 8.5, 1.8, size=38, color=WHITE, bold=True)
    add_text(slide, "NLP-based customer complaint analysis and triage", 0.85, 3.48, 7.9, 0.5, size=18, color="D6E4ED")
    add_text(slide, "Classify  |  Understand  |  Route", 0.85, 4.28, 7.0, 0.35, size=13, color=CYAN, bold=True)
    add_shape(slide, MSO_SHAPE.RECTANGLE, 0.85, 5.12, 7.6, 0.015, "56758C")
    add_text(slide, "Presented by  Harshal Vasudev Barhate", 0.85, 5.38, 5.6, 0.3, size=14, color=WHITE, bold=True)
    add_text(slide, "Roll No. 3", 0.85, 5.82, 2.0, 0.3, size=12, color=WHITE)
    add_text(slide, "Academic Year 2026-27", 3.0, 5.82, 3.1, 0.3, size=12, color=WHITE)
    add_text(slide, "Department of Computer Science and Engineering (AI & ML)", 0.85, 6.55, 8.3, 0.25, size=10, color="B7C9D7")
    add_footer(slide, 1, dark=True)

    # Slide 2: Introduction and objectives
    slide = content_slide(prs, 2, "01 / PROJECT OVERVIEW", "INTRODUCTION & OBJECTIVES", "Apply NLP to organize customer complaints and support consistent first-level triage.")
    add_card(slide, 0.68, 2.05, 5.8, 3.92, fill=WHITE)
    add_kicker(slide, "The challenge", 0.98, 2.32, color=CORAL)
    add_text(slide, "Free-form complaints\nare hard to scale", 0.98, 2.7, 5.0, 0.9, size=23, color=NAVY, bold=True)
    add_bullet(slide, "Manual review takes time as volume grows.", 1.0, 3.88, 5.0, size=13, h=0.42, dot=CORAL)
    add_bullet(slide, "Similar cases may be categorized inconsistently.", 1.0, 4.42, 5.0, size=13, h=0.52, dot=CORAL)
    add_bullet(slide, "Urgent issues can be misrouted or delayed.", 1.0, 5.04, 5.0, size=13, h=0.45, dot=CORAL)

    add_card(slide, 6.82, 2.05, 5.8, 3.92, fill=PALE_BLUE)
    add_kicker(slide, "Project objectives", 7.12, 2.32)
    add_text(slide, "Turn complaint text\ninto reviewable signals", 7.12, 2.7, 5.0, 0.9, size=23, color=NAVY, bold=True)
    add_bullet(slide, "Predict a category and show supporting terms.", 7.14, 3.88, 5.0, size=13, h=0.42)
    add_bullet(slide, "Estimate sentiment and priority transparently.", 7.14, 4.42, 5.0, size=13, h=0.42)
    add_bullet(slide, "Suggest a team and next action for human review.", 7.14, 4.96, 5.0, size=13, h=0.58)
    add_text(slide, "Decision support, not automated complaint resolution.", 7.14, 5.62, 4.9, 0.25, size=10, color=BLUE, bold=True)

    # Slide 3: Dataset and NLP pipeline
    slide = content_slide(prs, 3, "02 / DATA + NLP", "DATASET & NLP PIPELINE", "CFPB complaint narratives and product labels are used for the current category model.")
    add_metric_card(slide, 0.7, 2.0, 2.75, 1.05, "Local evaluation rows", "50,502", accent=BLUE)
    add_metric_card(slide, 3.65, 2.0, 2.75, 1.05, "Current labels", "3 categories", accent=TEAL, fill=PALE_TEAL)
    add_metric_card(slide, 6.6, 2.0, 2.75, 1.05, "Text representation", "TF-IDF", accent=GOLD, fill=PALE_GOLD)
    add_metric_card(slide, 9.55, 2.0, 2.95, 1.05, "Phrase range", "1- and 2-grams", accent=CORAL, fill=PALE_CORAL)

    steps = [
        ("01", "Complaint", "Narrative + Product label", BLUE),
        ("02", "Preprocess", "Lowercase, normalize, remove stop words, lemmatize", TEAL),
        ("03", "Vectorize", "Up to 10,000 TF-IDF features", GOLD),
        ("04", "Classify", "Linear SVM on sparse text vectors", CORAL),
        ("05", "Review", "Predicted category + confidence indicator", NAVY_2),
    ]
    x0, gap, box_w = 0.72, 0.18, 2.31
    for index, (number, title, detail, accent) in enumerate(steps):
        x = x0 + index * (box_w + gap)
        add_node(slide, x, 3.55, box_w, 1.48, f"{number}  {title}", detail, fill=WHITE, accent=accent)
        if index < len(steps) - 1:
            add_text(slide, ">", x + box_w + 0.035, 4.1, 0.14, 0.32, size=18, color=MUTED, bold=True, align=PP_ALIGN.CENTER)
    add_card(slide, 0.72, 5.4, 11.8, 0.76, fill=PALE_GOLD, line="EBD9AF")
    add_text(slide, "Sentiment is a separate TF-IDF + Logistic Regression baseline trained on NLTK Twitter Samples; it is not complaint-specific.", 0.95, 5.64, 11.25, 0.28, size=12, color=INK, bold=True)
    add_text(slide, "Labels in saved model: Credit Reporting / Other Personal Consumer Reports, Debt collection, Mortgage.", 0.75, 6.38, 11.8, 0.27, size=10, color=MUTED)

    # Slide 4: System architecture diagram
    slide = content_slide(prs, 4, "03 / SYSTEM DESIGN", "SYSTEM ARCHITECTURE", "The React frontend calls the API; training scripts run separately and persist model artifacts.")
    # Connectors first so they remain behind the nodes.
    add_arrow_line(slide, 2.75, 2.83, 2.75, 3.5, color="7893A8")
    add_arrow_line(slide, 4.65, 4.12, 5.0, 4.12, color="7893A8")
    add_arrow_line(slide, 10.55, 2.83, 9.65, 3.5, color=GOLD)
    add_arrow_line(slide, 6.2, 4.75, 3.3, 5.35, color="7893A8")
    add_arrow_line(slide, 8.8, 4.75, 9.65, 5.35, color="7893A8")

    add_node(slide, 0.72, 2.0, 4.0, 0.83, "React + Vite", "Analyzer, charts, filters, feedback", fill=PALE_BLUE, accent=BLUE)
    add_node(slide, 8.6, 2.0, 4.0, 0.83, "Training scripts", "Offline train and evaluate", fill=PALE_GOLD, accent=GOLD)
    add_node(slide, 0.72, 3.5, 4.0, 1.25, "FastAPI service", "Validates requests; serves analysis, dashboard, feedback, and retrain endpoints", fill=WHITE, accent=BLUE)
    add_node(slide, 5.0, 3.5, 7.6, 1.25, "Shared Python logic", "Preprocessing | Linear SVM | sentiment | priority | department | risk and recommendations", fill=WHITE, accent=TEAL)
    add_text(slide, "HTTP / JSON", 0.93, 3.0, 1.8, 0.22, size=9, color=MUTED, bold=True)
    add_text(slide, "train / evaluate", 10.4, 3.05, 1.65, 0.22, size=9, color=MUTED, bold=True)
    add_node(slide, 0.72, 5.35, 5.1, 1.02, "Model artifacts", "Joblib estimators + vectorizers; JSON evaluation metrics", fill=PALE_GOLD, accent=GOLD)
    add_node(slide, 7.5, 5.35, 5.1, 1.02, "Local data", "CFPB CSV for summaries | JSONL feedback | retraining uploads", fill=PALE_CORAL, accent=CORAL)
    add_text(slide, "Training scripts create model artifacts separately; inference loads them without retraining per complaint.", 0.8, 6.55, 11.7, 0.28, size=10, color=MUTED, align=PP_ALIGN.CENTER)

    # Slide 5: Models and evaluation
    slide = content_slide(prs, 5, "04 / MODEL RESULTS", "MODEL TRAINING & EVALUATION", "Saved held-out evaluation results; scores describe this dataset and split.")
    add_text(slide, "Stratified 75 / 25 split  |  seed 42  |  TF-IDF: max 10,000 features, unigrams + bigrams", 0.72, 2.02, 11.8, 0.28, size=11, color=MUTED, bold=True)
    rows = [
        ["Model", "Accuracy", "Macro P", "Macro R", "Macro F1"],
        ["Linear SVM", "96.32%", "92.39%", "94.25%", "93.29%"],
        ["Logistic Regression", "94.08%", "86.76%", "94.73%", "90.09%"],
        ["Naive Bayes", "89.55%", "79.61%", "89.15%", "83.55%"],
    ]
    add_table(slide, rows, 0.72, 2.52, 7.2, 2.15, [2.3, 1.2, 1.2, 1.2, 1.3])
    add_card(slide, 8.25, 2.5, 4.33, 1.55, fill=PALE_TEAL)
    add_kicker(slide, "Selected category model", 8.53, 2.75, w=3.55)
    add_text(slide, "Linear SVM", 8.53, 3.08, 3.6, 0.42, size=23, color=NAVY, bold=True)
    add_text(slide, "Highest macro F1 in the saved comparison.", 8.53, 3.57, 3.55, 0.3, size=11, color=MUTED)
    add_card(slide, 8.25, 4.3, 4.33, 1.72, fill=PALE_GOLD, line="EBD9AF")
    add_kicker(slide, "Sentiment baseline", 8.53, 4.56, w=3.55, color=GOLD)
    add_text(slide, "75.00% accuracy", 8.53, 4.9, 3.55, 0.35, size=19, color=NAVY, bold=True)
    add_text(slide, "NLTK Twitter Samples; not complaint-domain validation.", 8.53, 5.34, 3.5, 0.48, size=10, color=MUTED)
    add_text(slide, "Macro F1 weighs each category equally. The displayed SVM confidence is not a calibrated probability.", 0.78, 5.55, 7.1, 0.48, size=11, color=MUTED)

    # Slide 6: Technology stack and implementation
    slide = content_slide(prs, 6, "05 / IMPLEMENTATION", "TECH STACK & IMPLEMENTATION", "Each layer has a focused role; final decisions remain with a human reviewer.")
    tech_cards = [
        (0.72, 2.0, "NLP + MACHINE LEARNING", "Python | Pandas | NLTK | scikit-learn | Joblib", "Clean text, build TF-IDF vectors, train and load the category and sentiment models.", BLUE, PALE_BLUE),
        (6.78, 2.0, "API + SERVICES", "FastAPI | Pydantic | Uvicorn", "Validate requests and connect the React dashboard to the shared Python inference modules.", TEAL, PALE_TEAL),
        (0.72, 3.8, "USER INTERFACE", "React | Vite | Recharts | Lucide | CSS", "Deliver complaint entry, result review, analytics, theme switching, and responsive navigation.", GOLD, PALE_GOLD),
        (6.78, 3.8, "QUALITY + DELIVERY", "Pytest | Joblib | Render config", "Test core logic, persist trained artifacts, and deploy the API with a static frontend.", CORAL, PALE_CORAL),
    ]
    for x, y, label, tech, detail, accent, fill in tech_cards:
        add_card(slide, x, y, 5.82, 1.48, fill=fill)
        add_kicker(slide, label, x + 0.25, y + 0.2, color=accent)
        add_text(slide, tech, x + 0.25, y + 0.5, 5.3, 0.28, size=12, color=NAVY, bold=True)
        add_text(slide, detail, x + 0.25, y + 0.87, 5.25, 0.45, size=10, color=MUTED)
    add_card(slide, 0.72, 5.63, 11.88, 0.78, fill=NAVY, line=NAVY)
    add_text(slide, "Human review required", 0.98, 5.83, 2.05, 0.27, size=12, color=CYAN, bold=True)
    add_text(slide, "Priority, historical dashboard sentiment, routing, and risk use heuristics; no authentication or rate limiting is enabled by default.", 3.04, 5.81, 9.25, 0.38, size=10, color=WHITE)

    # Slide 7: Demonstration only - analyzer and output
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, NAVY)
    add_kicker(slide, "PROJECT DEMONSTRATION", 0.62, 0.4, color=CYAN)
    add_text(slide, "DEMO 01 | COMPLAINT ANALYZER", 0.62, 0.74, 8.5, 0.52, size=24, color=WHITE, bold=True)
    add_text(slide, "Sample input: A debt collector continues contacting me about a debt I already paid.", 0.65, 1.35, 11.9, 0.35, size=12, color="D2E0E9")
    add_card(slide, 0.62, 1.92, 8.35, 4.45, fill="203548", line="39546A")
    slide.shapes.add_picture(str(ANALYZER_IMAGE), Inches(0.76), Inches(2.05), width=Inches(8.07), height=Inches(4.22))
    add_text(slide, "LIVE MODEL OUTPUT", 9.3, 2.02, 3.0, 0.24, size=9, color=CYAN, bold=True)
    outputs = [
        ("CATEGORY", "Debt collection", CYAN),
        ("SENTIMENT", "NEGATIVE", "F3A196"),
        ("PRIORITY", "HIGH", "F3A196"),
        ("DEPARTMENT", "Debt Resolution Team", CYAN),
        ("RISK", "100 / 100 | HIGH", "F3C66D"),
    ]
    y = 2.38
    for label, value, accent in outputs:
        add_card(slide, 9.28, y, 3.35, 0.66, fill="203548", line="39546A")
        add_text(slide, label, 9.48, y + 0.1, 1.25, 0.17, size=8, color="B7C9D7", bold=True)
        add_text(slide, value, 9.48, y + 0.31, 2.95, 0.25, size=13, color=accent, bold=True)
        y += 0.77
    add_text(slide, "NEXT STEP", 9.32, 6.32, 1.4, 0.2, size=9, color=CYAN, bold=True)
    add_text(slide, "Escalate and verify the balance, payment history, and contact records.", 9.32, 6.56, 3.2, 0.4, size=10, color=WHITE)
    add_footer(slide, 7, dark=True)

    # Slide 8: Demonstration only - analytics and concise summary
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, PAPER)
    add_kicker(slide, "PROJECT DEMONSTRATION", 0.62, 0.4, color=TEAL)
    add_text(slide, "DEMO 02 | ANALYTICS & SUMMARY", 0.62, 0.74, 10.0, 0.52, size=24, color=NAVY, bold=True)
    add_text(slide, "Current dataset overview and saved held-out model results", 0.65, 1.35, 8.0, 0.3, size=12, color=MUTED)
    add_card(slide, 0.62, 1.9, 8.25, 3.05, fill=WHITE)
    slide.shapes.add_picture(str(ANALYTICS_IMAGE), Inches(0.75), Inches(2.08), width=Inches(7.98), height=Inches(2.72))
    add_metric_card(slide, 9.18, 1.92, 3.43, 0.92, "Complaint records", "50,502", accent=BLUE)
    add_metric_card(slide, 9.18, 3.02, 3.43, 0.92, "Category accuracy", "96.32%", accent=TEAL, fill=PALE_TEAL)
    add_metric_card(slide, 9.18, 4.12, 3.43, 0.92, "Macro F1", "93.29%", accent=GOLD, fill=PALE_GOLD)
    add_text(slide, "PROJECT SUMMARY", 0.72, 5.26, 2.3, 0.22, size=9, color=TEAL, bold=True)
    add_text(slide, "NLP + TF-IDF + Linear SVM", 0.72, 5.62, 3.75, 0.35, size=15, color=NAVY, bold=True)
    add_text(slide, "Classifies complaints and exposes reviewable evidence.", 0.72, 6.0, 3.65, 0.42, size=10, color=MUTED)
    add_text(slide, "React + FastAPI", 4.76, 5.62, 3.5, 0.35, size=15, color=NAVY, bold=True)
    add_text(slide, "Interactive analyzer, API, and dataset analytics.", 4.76, 6.0, 3.7, 0.42, size=10, color=MUTED)
    add_text(slide, "Human-reviewed triage", 8.83, 5.62, 3.6, 0.35, size=15, color=NAVY, bold=True)
    add_text(slide, "Rules are transparent; predictions are decision support, not final decisions.", 8.83, 6.0, 3.7, 0.48, size=10, color=MUTED)
    add_text(slide, "Historical sentiment and priority charts are keyword-derived; sentiment model is a Twitter baseline.", 0.74, 6.62, 11.85, 0.24, size=9, color=MUTED)
    add_footer(slide, 8)

    if len(prs.slides) != 8:
        raise RuntimeError(f"Expected exactly 8 slides, built {len(prs.slides)}")

    prs.save(OUTPUT)
    print(f"Created {OUTPUT}")
    print(f"Slide count: {len(prs.slides)}")
    print("Last two slides: project demonstration only")


if __name__ == "__main__":
    build_deck()
