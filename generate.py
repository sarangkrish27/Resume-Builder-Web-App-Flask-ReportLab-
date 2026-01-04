from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph, Frame, Spacer
from reportlab.lib.units import inch
from reportlab.lib.colors import black, HexColor

def create_resume(uname, phone, email, hname, city, state, desc, experiences, education, skills, languages, output="temp_resume/resume.pdf"):
    # Page Setup
    margin = 0.75 * inch
    page_width, page_height = LETTER
    col_gap = 0.4 * inch
    
    c = canvas.Canvas(output, pagesize=LETTER)

    # -------- STYLES -------- #
    name_style = ParagraphStyle(
        "name", fontName="Helvetica-Bold", fontSize=32, textColor=black,
        leading=34
    )
    subtitle_style = ParagraphStyle(
        "subtitle", fontName="Helvetica", fontSize=11, leading=14, textColor=black
    )
    section_header = ParagraphStyle(
        "section_header", fontName="Helvetica-Bold", fontSize=10,
        leading=12, textColor=HexColor("#3B5998")
    )
    item_title = ParagraphStyle(
        "item_title", fontName="Helvetica-Bold", fontSize=11, leading=14
    )
    item_body = ParagraphStyle(
        "item_body", fontName="Helvetica", fontSize=10, leading=13
    )

    # -------- COLUMN FRAMES -------- #
    left_col_width = (page_width - 2 * margin - col_gap) * 0.65
    right_col_width = (page_width - 2 * margin - col_gap) * 0.35

    left_frame = Frame(margin, margin, left_col_width, page_height - margin * 2, showBoundary=0)
    right_frame = Frame(margin + left_col_width + col_gap, margin,
                        right_col_width, page_height - margin * 2, showBoundary=0)

    # -------- LEFT COLUMN CONTENT -------- #
    left_content = [
        Paragraph(uname, name_style),
        Spacer(1, 6),
        Paragraph(desc, subtitle_style),
        Spacer(1, 18),
        Paragraph("EXPERIENCE", section_header),
        Spacer(1, 6),
    ]
    
    # Add experience entries dynamically
    for exp in experiences:
        left_content.extend([
            Paragraph(f"{exp['company']}, {exp['location']} — {exp['job_title']}", item_title),
            Paragraph(f"{exp['start_date']} - {exp['end_date']}", subtitle_style),
            Spacer(1, 12),
        ])
    for edu in education:
        left_content.extend([
            Paragraph("EDUCATION", section_header),
            Spacer(1, 6),
            Paragraph(f"{edu['school']}, {edu['slocation']} — {edu['degree']}", item_title),
            Paragraph(f"{edu['sstart_date']} - {edu['send_date']}", subtitle_style),
            Spacer(1, 12),
        ])

    # -------- RIGHT COLUMN CONTENT -------- #
    contact_info = f"{hname}<br/>{city}, {state}<br/>{phone}<br/>{email}"
    
    right_content = [
        Paragraph(contact_info, item_body),
        Spacer(1, 20),
        Paragraph("SKILLS", section_header),
        Spacer(1, 6),
    ]
    
    # Add skills dynamically
    skills_text = "<br/>".join([f"{skill['name']} - {skill['level']}" for skill in skills])
    right_content.append(Paragraph(skills_text, item_body))
    right_content.append(Spacer(1, 14))
    
    # Add languages dynamically
    right_content.append(Paragraph("LANGUAGES", section_header))
    right_content.append(Spacer(1, 6))
    languages_text = "<br/>".join([f"{lang['name']} - {lang['proficiency']}" for lang in languages])
    right_content.append(Paragraph(languages_text, item_body))

    # -------- DRAW TWO COLUMNS -------- #
    left_frame.addFromList(left_content, c)
    right_frame.addFromList(right_content, c)

    c.save()
    print("PDF generated:", output)
    return 0