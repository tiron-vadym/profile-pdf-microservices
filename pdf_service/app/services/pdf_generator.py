from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from io import BytesIO


def generate_user_pdf(user: dict) -> bytes:
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    text = c.beginText(50, 700)

    text.textLine(f"User Profile")
    text.textLine(f"ID: {user.get('sub')}")
    text.textLine(f"Email: {user.get('email')}")
    text.textLine(f"Name: {user.get('name', '')}")
    text.textLine(f"Surname: {user.get('surname', '')}")

    c.drawText(text)
    c.showPage()
    c.save()

    buffer.seek(0)
    return buffer.read()
