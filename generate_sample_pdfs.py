from reportlab.lib.pagesizes import LETTER
from reportlab.pdfgen import canvas
from pathlib import Path

def create_policy_pdf(path, policy_id, year, text_lines):
    c = canvas.Canvas(path, pagesize=LETTER)
    c.setTitle(f"Policy {policy_id} - {year}")

    c.setFont("Helvetica", 12)
    y = 750
    for line in text_lines:
        c.drawString(72, y, line)
        y -= 20
        if y < 100:
            c.showPage()
            c.setFont("Helvetica", 12)
            y = 750
    c.save()

# Ensure directories exist
Path("data/pdfs_2024").mkdir(parents=True, exist_ok=True)
Path("data/pdfs_2025").mkdir(parents=True, exist_ok=True)

# Policy 101 - 2024 version
create_policy_pdf(
    "data/pdfs_2024/policy_101.pdf",
    101, 2024,
    [
        "Policy Number: 101",
        "Insured Name: John Doe",
        "Coverage: Home and Property Insurance",
        "Premium: $1,200 per year",
        "Deductible: $500",
        "Includes flood coverage",
        "Issued by SafeHome Insurance Co.",
    ]
)

# Policy 101 - 2025 version (slightly changed)
create_policy_pdf(
    "data/pdfs_2025/policy_101.pdf",
    101, 2025,
    [
        "Policy Number: 101",
        "Insured Name: John Doe",
        "Coverage: Home and Property Insurance",
        "Premium: $1,350 per year",
        "Deductible: $500",
        "Includes flood and earthquake coverage",
        "Issued by SafeHome Insurance Co.",
    ]
)

# Policy 102 - 2024 version
create_policy_pdf(
    "data/pdfs_2024/policy_102.pdf",
    102, 2024,
    [
        "Policy Number: 102",
        "Insured Name: Jane Smith",
        "Coverage: Auto Insurance - Standard Plan",
        "Premium: $900 per year",
        "Deductible: $250",
        "Coverage includes theft and fire damage",
        "Issued by RoadSure Insurance",
    ]
)

# Policy 102 - 2025 version (modified coverage)
create_policy_pdf(
    "data/pdfs_2025/policy_102.pdf",
    102, 2025,
    [
        "Policy Number: 102",
        "Insured Name: Jane Smith",
        "Coverage: Auto Insurance - Premium Plan",
        "Premium: $1,050 per year",
        "Deductible: $250",
        "Coverage includes theft, fire, and roadside assistance",
        "Issued by RoadSure Insurance",
    ]
)

print("✅ Sample PDFs created under data/pdfs_2024/ and data/pdfs_2025/")
