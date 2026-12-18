from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

# 한글 폰트 등록
pdfmetrics.registerFont(
    TTFont('MalgunGothic', 'C:/Windows/Fonts/malgun.ttf')
)

pdf = SimpleDocTemplate("bible_writing.pdf")

styles = getSampleStyleSheet()
styles['Normal'].fontName = 'MalgunGothic'

story = [
    Paragraph("태초에 하나님이 천지를 창조하시니라", styles['Normal'])
]

pdf.build(story)