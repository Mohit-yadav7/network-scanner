from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table

def generate_report(target, results):
    file_name = f"reports/{target}_report.pdf"
    doc = SimpleDocTemplate(file_name)
    elements = []
    styles = getSampleStyleSheet()
    
    elements.append(Paragraph(f"Scan Report for {target}", styles['Heading1']))
    elements.append(Spacer(1, 20))
    
    data = [["Port", "Service"]]
    
    for item in results:
        data.append([str(item["port"]), item["service"]])
    
    table = Table(data)
    elements.append(table)
    
    doc.build(elements)
    
    print(f"Report saved as {file_name}")
