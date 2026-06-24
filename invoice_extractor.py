import os
import json
import pdfplumber

from dotenv import load_dotenv
from openai import OpenAI

# ==========================================
# Load Environment Variables
# ==========================================

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# ==========================================
# Extract Data Using AI
# ==========================================

def extract_invoice_data(text):

    prompt = f"""
You are an invoice data extraction system.

Extract invoice information from the text below.

Return ONLY a valid JSON object.

Rules:
- Do not explain anything.
- Do not include markdown.
- Do not use ```json.
- Missing values must be null.
- Never guess values.

Required fields:

{{
    "invoice_number": null,
    "invoice_date": null,
    "due_date": null,
    "billed_by": null,
    "billed_to": null,
    "line_items": [],
    "subtotal": null,
    "discount": null,
    "tax_or_gst": null,
    "total_amount": null,
    "currency": null,
    "payment_method": null,
    "notes": null
}}

Invoice Text:

{text}
"""

    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    raw_response = response.choices[0].message.content

    print("\n========== AI RESPONSE ==========\n")
    print(raw_response)

    # Remove markdown fences if model adds them
    raw_response = raw_response.replace("```json", "")
    raw_response = raw_response.replace("```", "")
    raw_response = raw_response.strip()

    try:
        return json.loads(raw_response)

    except json.JSONDecodeError:
        print("\n❌ JSON Parsing Failed")
        return {
            "error": "Invalid JSON returned by model",
            "raw_response": raw_response
        }

# ==========================================
# Read PDF
# ==========================================

import os

invoice_folder = "invoices"

for pdf_file in os.listdir(invoice_folder):

    if pdf_file.endswith(".pdf"):

        pdf_path = os.path.join(invoice_folder, pdf_file)

        print(f"\nProcessing: {pdf_file}")

all_text = ""

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:

        text = page.extract_text()

        if text:
            all_text += text + "\n"

# ==========================================
# Clean Text
# ==========================================

cleaned_text = "\n".join(
    line.strip()
    for line in all_text.split("\n")
    if line.strip()
)

print("\n========== CLEANED TEXT ==========\n")
print(cleaned_text[:1000])

print("\n")
print("=" * 50)
print("TOTAL CHARACTERS:", len(cleaned_text))
print("=" * 50)

# ==========================================
# Extract Invoice Data
# ==========================================
print("\n===== EXTRACTED TEXT =====\n")
print(cleaned_text[:3000])
'''for pdf_file in os.listdir("invoices"):

    if pdf_file.endswith(".pdf"):

        pdf_path = os.path.join("invoices", pdf_file)

        # extract text
        # clean text

        try:
            invoice_data = extract_invoice_data(cleaned_text)

        except Exception as e:
            print(f"Error processing {pdf_file}: {e}")
            invoice_data = {}

        # save JSON

# ==========================================
# Save JSON
# ==========================================

output_file = pdf_file.replace(".pdf", ".json")

with open(
    f"outputs/{output_file}",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        invoice_data,
        file,
        indent=4,
        ensure_ascii=False
    )'''
invoice_folder = "invoices"

os.makedirs("outputs", exist_ok=True)

for pdf_file in os.listdir(invoice_folder):

    if pdf_file.endswith(".pdf"):

        pdf_path = os.path.join(invoice_folder, pdf_file)

        print(f"\nProcessing: {pdf_file}")

        # Extract PDF text
        all_text = ""

        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()

                if text:
                    all_text += text + "\n"

        cleaned_text = "\n".join(
            line.strip()
            for line in all_text.split("\n")
            if line.strip()
        )

        try:
            invoice_data = extract_invoice_data(cleaned_text)

        except Exception as e:
            print(f"Error processing {pdf_file}: {e}")
            continue

        output_file = pdf_file.replace(".pdf", ".json")

        with open(
            os.path.join("outputs", output_file),
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                invoice_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"Saved: {output_file}")
# ==========================================
# Display Output
# ==========================================

print("\n========== FINAL OUTPUT ==========\n")

for key, value in invoice_data.items():
    print(f"{key}: {value}")

print("\n✅ JSON file saved successfully!")
print("📁 outputs/output_invoice_1.json")
