import markdown
from fpdf import FPDF

# Initialize FPDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=12)
pdf.set_auto_page_break(auto=True, margin=15)

try:
    with open("Novamarket_Project_Report.md", "r", encoding="utf-8") as f:
        text = f.read()

    # Sanitize unicode characters that fpdf default font does not support
    text = text.replace('—', '-').replace('–', '-')
    text = text.replace('‘', "'").replace('’', "'")
    text = text.replace('“', '"').replace('”', '"')
    
    # Convert markdown to html
    html = markdown.markdown(text)
    
    # Write HTML strictly using FPDF2 built-in html handler
    pdf.write_html(html)
    
    # Output file
    pdf.output("Novamarket_Project_Report.pdf")
    print("Success: Novamarket_Project_Report.pdf generated.")
except Exception as e:
    print(f"Error generating PDF: {e}")
