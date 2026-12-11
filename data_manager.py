import pandas as pd
from pathlib import Path
from datetime import datetime
import uuid

# =====================================================
# DIRECTORY CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

CURRENT_FILE = DATA_DIR / "farmer_soil_data.csv"
HISTORY_FILE = DATA_DIR / "soil_test_history.csv"

COLUMNS = [
    "test_id",
    "farmer_id",
    "farmer_name",
    "test_date",
    "soil_type",
    "ph",
    "nitrogen",
    "phosphorus",
    "potassium",
    "organic_carbon",
    "electrical_conductivity",
    "report_filename",
    "updated_at"
]


# =====================================================
# INITIALIZE DATA FILES
# =====================================================

def initialize_files():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for file in [CURRENT_FILE, HISTORY_FILE]:

        if not file.exists():
            pd.DataFrame(columns=COLUMNS).to_csv(
                file, index=False
            )


# =====================================================
# READ CSV SAFELY
# =====================================================

def read_csv_safely(file):

    initialize_files()

    try:
        df = pd.read_csv(file)

        # Ensure all required columns exist
        for column in COLUMNS:
            if column not in df.columns:
                df[column] = None

        # Ensure updated_at exists
        if "updated_at" not in df.columns:
            df["updated_at"] = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

        return df[COLUMNS]

    except (pd.errors.EmptyDataError, pd.errors.ParserError):
        return pd.DataFrame(columns=COLUMNS)

# =====================================================
# LOAD FARMER DATA
# =====================================================

def load_farmer_data():

    return read_csv_safely(CURRENT_FILE)


# =====================================================
# LOAD SOIL TEST HISTORY
# =====================================================

def load_history():

    return read_csv_safely(HISTORY_FILE)


# =====================================================
# SAVE / UPDATE FARMER RECORD
# =====================================================

def save_farmer_data(record):

    initialize_files()

    current_df = load_farmer_data()
    history_df = load_history()

    record = record.copy()

    record["test_id"] = str(uuid.uuid4())
    record["updated_at"] = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    farmer_id = str(record["farmer_id"]).strip()

    if not farmer_id:
        raise ValueError("Farmer ID cannot be empty.")

    record["farmer_id"] = farmer_id

    new_record = pd.DataFrame([record])

    for column in COLUMNS:
        if column not in new_record.columns:
            new_record[column] = None

    new_record = new_record[COLUMNS]

    # Update existing farmer or add new farmer
    if not current_df.empty:

        current_df["farmer_id"] = (
            current_df["farmer_id"].astype(str).str.strip()
        )

        current_df = current_df[
            current_df["farmer_id"].str.upper()
            != farmer_id.upper()
        ]

    current_df = pd.concat(
        [current_df, new_record],
        ignore_index=True
    )

    # Preserve every soil test in history
    history_df = pd.concat(
        [history_df, new_record],
        ignore_index=True
    )

    current_df.to_csv(CURRENT_FILE, index=False)
    history_df.to_csv(HISTORY_FILE, index=False)

    return True


# =====================================================
# GET FARMER
# =====================================================

def get_farmer(farmer_id):

    df = load_farmer_data()

    if df.empty:
        return None

    result = df[
        df["farmer_id"].astype(str).str.strip().str.upper()
        == str(farmer_id).strip().upper()
    ]

    if result.empty:
        return None

    return result.iloc[0].to_dict()


# =====================================================
# GET FARMER HISTORY
# =====================================================

def get_farmer_history(farmer_id):

    df = load_history()

    if df.empty:
        return df

    return df[
        df["farmer_id"].astype(str).str.strip().str.upper()
        == str(farmer_id).strip().upper()
    ].sort_values("test_date", ascending=False)


# =====================================================
# DELETE FARMER
# =====================================================

def delete_farmer(farmer_id):

    df = load_farmer_data()

    if df.empty:
        return False

    updated_df = df[
        df["farmer_id"].astype(str).str.strip().str.upper()
        != str(farmer_id).strip().upper()
    ]

    if len(updated_df) == len(df):
        return False

    updated_df.to_csv(CURRENT_FILE, index=False)

    return True


# =====================================================
# INITIALIZE ON IMPORT
# =====================================================

initialize_files()