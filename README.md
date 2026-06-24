# GenAI Invoice Extractor

## Overview
This project extracts structured invoice information from PDF invoices using Generative AI and exports the results as JSON.

## Features
- PDF text extraction using pdfplumber
- AI-powered invoice understanding using OpenRouter
- Structured JSON output
- Multiple invoice processing
- Error handling

## Technologies Used
- Python
- PDFPlumber
- OpenRouter API
- JSON
- python-dotenv

## Folder Structure

invoice-extractor-genai/
│
├── invoices/
├── outputs/
├── invoice_extractor.py
├── requirements.txt
├── README.md
└── .env

## How to Run

1. Install dependencies

pip install -r requirements.txt

2. Add OpenRouter API key in .env

OPENROUTER_API_KEY=your_api_key

3. Run

python invoice_extractor.py

## Workflow

PDF Invoice
↓
Text Extraction
↓
Prompt Engineering
↓
OpenRouter LLM
↓
JSON Output