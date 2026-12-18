from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

pdf = SimpleDocTemplate("bible_writing.pdf")
styles = getSampleStyleSheet()

story = []

verse = "태초에 하나님이 천지를 창조하시니라 (창 1:1)"

story.append(Paragraph(verse, styles['Normal']))
story.append(Spacer(1, 20))

for _ in range(10):
    story.append(Paragraph("_" * 80, styles['Normal']))
    story.append(Spacer(1, 12))

pdf.build(story)

print("PDF 생성 완료")