import markdown
from fpdf import FPDF, HTMLMixin

class PDF(FPDF, HTMLMixin):
    pass

with open("project_guide.md", "r", encoding="utf-8") as f:
    text = f.read()

html = markdown.markdown(text)
# We might need to handle hr tags natively or just let fpdf handle it
pdf = PDF()
pdf.add_page()
pdf.set_font("Helvetica", size=12)
try:
    pdf.write_html(html)
    pdf.output("project_guide.pdf")
    print("Success")
except Exception as e:
    print(f"Error: {e}")
