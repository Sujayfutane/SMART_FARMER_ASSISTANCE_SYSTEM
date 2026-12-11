# ============================================================
# SMART FARMER ASSISTANCE SYSTEM
# SOIL REPORT EXTRACTION MODULE
# ============================================================

import re
import pandas as pd

from pypdf import PdfReader
from io import BytesIO


# ============================================================
# 1. PDF TEXT EXTRACTION
# ============================================================

def extract_pdf_text(uploaded_file):

    try:
        pdf_bytes = uploaded_file.read()

        pdf_file = BytesIO(pdf_bytes)

        reader = PdfReader(pdf_file)

        extracted_text = ""

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found in PDF. "
                "The PDF may be scanned or image-based."
            )

        return extracted_text

    except Exception as e:

        raise ValueError(
            f"PDF extraction failed: {str(e)}"
        )


# ============================================================
# 2. EXTRACT SOIL PARAMETERS FROM TEXT
# ============================================================

def extract_soil_parameters(text):

    soil_data = {
        "ph": None,
        "nitrogen": None,
        "phosphorus": None,
        "potassium": None,
        "organic_carbon": None,
        "electrical_conductivity": None
    }

    patterns = {

        "ph": [
            r"\bpH\b\s*[:=-]?\s*(\d+(?:\.\d+)?)"
        ],

        "nitrogen": [
            r"\bNitrogen\b\s*[:=-]?\s*(\d+(?:\.\d+)?)",
            r"\bN\b\s*[:=-]\s*(\d+(?:\.\d+)?)"
        ],

        "phosphorus": [
            r"\bPhosphorus\b\s*[:=-]?\s*(\d+(?:\.\d+)?)",
            r"\bP\b\s*[:=-]\s*(\d+(?:\.\d+)?)"
        ],

        "potassium": [
            r"\bPotassium\b\s*[:=-]?\s*(\d+(?:\.\d+)?)",
            r"\bK\b\s*[:=-]\s*(\d+(?:\.\d+)?)"
        ],

        "organic_carbon": [
            r"\bOrganic\s+Carbon\b\s*[:=-]?\s*(\d+(?:\.\d+)?)",
            r"\bOC\b\s*[:=-]\s*(\d+(?:\.\d+)?)"
        ],

        "electrical_conductivity": [
            r"\bElectrical\s+Conductivity\b\s*[:=-]?\s*(\d+(?:\.\d+)?)",
            r"\bEC\b\s*[:=-]?\s*(\d+(?:\.\d+)?)"
        ]
    }

    for parameter, expressions in patterns.items():

        for expression in expressions:

            match = re.search(
                expression,
                text,
                re.IGNORECASE
            )

            if match:

                try:
                    soil_data[parameter] = float(
                        match.group(1)
                    )

                    break

                except ValueError:
                    continue

    return soil_data


# ============================================================
# 3. CSV REPORT EXTRACTION
# ============================================================

def extract_csv_report(uploaded_file):

    try:

        uploaded_file.seek(0)

        df = pd.read_csv(uploaded_file)

        df.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in df.columns
        ]

        soil_data = {
            "ph": None,
            "nitrogen": None,
            "phosphorus": None,
            "potassium": None,
            "organic_carbon": None,
            "electrical_conductivity": None
        }

        column_mapping = {

            "ph": ["ph", "soil_ph"],

            "nitrogen": [
                "nitrogen",
                "n",
                "available_nitrogen"
            ],

            "phosphorus": [
                "phosphorus",
                "p",
                "available_phosphorus"
            ],

            "potassium": [
                "potassium",
                "k",
                "available_potassium"
            ],

            "organic_carbon": [
                "organic_carbon",
                "organiccarbon",
                "oc"
            ],

            "electrical_conductivity": [
                "electrical_conductivity",
                "ec",
                "conductivity"
            ]
        }

        for parameter, possible_columns in column_mapping.items():

            for column in possible_columns:

                if column in df.columns:

                    value = pd.to_numeric(
                        df[column],
                        errors="coerce"
                    ).dropna()

                    if not value.empty:

                        soil_data[parameter] = float(
                            value.iloc[0]
                        )

                        break

        return soil_data

    except Exception as e:

        raise ValueError(
            f"CSV extraction failed: {str(e)}"
        )


# ============================================================
# 4. EXCEL REPORT EXTRACTION
# ============================================================

def extract_excel_report(uploaded_file):

    try:

        uploaded_file.seek(0)

        df = pd.read_excel(uploaded_file)

        df.columns = [
            str(column).strip().lower().replace(" ", "_")
            for column in df.columns
        ]

        soil_data = {
            "ph": None,
            "nitrogen": None,
            "phosphorus": None,
            "potassium": None,
            "organic_carbon": None,
            "electrical_conductivity": None
        }

        column_mapping = {

            "ph": ["ph", "soil_ph"],

            "nitrogen": [
                "nitrogen",
                "n",
                "available_nitrogen"
            ],

            "phosphorus": [
                "phosphorus",
                "p",
                "available_phosphorus"
            ],

            "potassium": [
                "potassium",
                "k",
                "available_potassium"
            ],

            "organic_carbon": [
                "organic_carbon",
                "organiccarbon",
                "oc"
            ],

            "electrical_conductivity": [
                "electrical_conductivity",
                "ec",
                "conductivity"
            ]
        }

        for parameter, possible_columns in column_mapping.items():

            for column in possible_columns:

                if column in df.columns:

                    value = pd.to_numeric(
                        df[column],
                        errors="coerce"
                    ).dropna()

                    if not value.empty:

                        soil_data[parameter] = float(
                            value.iloc[0]
                        )

                        break

        return soil_data

    except Exception as e:

        raise ValueError(
            f"Excel extraction failed: {str(e)}"
        )


# ============================================================
# 5. MAIN SOIL REPORT PROCESSING FUNCTION
# ============================================================

def process_soil_report(uploaded_file):

    if uploaded_file is None:

        raise ValueError(
            "Please upload a soil testing report."
        )

    filename = uploaded_file.name.lower()

    # PDF REPORT
    if filename.endswith(".pdf"):

        text = extract_pdf_text(uploaded_file)

        soil_data = extract_soil_parameters(text)

    # CSV REPORT
    elif filename.endswith(".csv"):

        soil_data = extract_csv_report(uploaded_file)

    # EXCEL REPORT
    elif filename.endswith((".xlsx", ".xls")):

        soil_data = extract_excel_report(uploaded_file)

    else:

        raise ValueError(
            "Unsupported file format. "
            "Upload PDF, CSV, XLS or XLSX."
        )

    # Check extracted values

    extracted_count = sum(
        value is not None
        for value in soil_data.values()
    )

    if extracted_count == 0:

        raise ValueError(
            "No soil parameters could be extracted. "
            "Please check the report format and enter "
            "the values manually."
        )

    return soil_data


# ============================================================
# END OF SOIL REPORT MODULE
# ============================================================