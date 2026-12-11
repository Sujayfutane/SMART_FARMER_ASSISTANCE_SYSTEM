import pandas as pd
import numpy as np

from pathlib import Path
from datetime import datetime, timedelta
import uuid


# ============================================================
# DIRECTORY CONFIGURATION
# ============================================================

DATA_DIR = Path("data")

DATA_DIR.mkdir(exist_ok=True)

CURRENT_FILE = DATA_DIR / "farmer_soil_data.csv"
HISTORY_FILE = DATA_DIR / "soil_test_history.csv"

np.random.seed(42)


# ============================================================
# DATA COLUMNS
# ============================================================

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


# ============================================================
# DEMONSTRATION FARMERS
# ============================================================

farmers = [

    ("FARMER001", "Rajesh Patil", "Black Soil"),
    ("FARMER002", "Suresh Sharma", "Red Soil"),
    ("FARMER003", "Amit Verma", "Alluvial Soil"),
    ("FARMER004", "Vijay Deshmukh", "Black Soil"),
    ("FARMER005", "Ramesh Pawar", "Loamy Soil"),

    ("FARMER006", "Sunil Jadhav", "Red Soil"),
    ("FARMER007", "Mahesh Kulkarni", "Black Soil"),
    ("FARMER008", "Anil Singh", "Sandy Soil"),
    ("FARMER009", "Prakash More", "Alluvial Soil"),
    ("FARMER010", "Deepak Yadav", "Clay Soil"),

    ("FARMER011", "Ganesh Shinde", "Black Soil"),
    ("FARMER012", "Santosh Gupta", "Loamy Soil"),
    ("FARMER013", "Manoj Kumar", "Red Soil"),
    ("FARMER014", "Ashok Pawar", "Alluvial Soil"),
    ("FARMER015", "Kiran Patil", "Black Soil")

]


# ============================================================
# SOIL DATA GENERATION
# ============================================================

soil_profiles = {

    "Black Soil": {
        "ph": (6.5, 8.0),
        "nitrogen": (180, 300),
        "phosphorus": (20, 55),
        "potassium": (150, 300),
        "organic_carbon": (0.4, 0.9),
        "ec": (0.2, 1.2)
    },

    "Red Soil": {
        "ph": (5.2, 6.8),
        "nitrogen": (100, 220),
        "phosphorus": (15, 40),
        "potassium": (90, 200),
        "organic_carbon": (0.3, 0.7),
        "ec": (0.1, 0.8)
    },

    "Alluvial Soil": {
        "ph": (6.2, 7.5),
        "nitrogen": (180, 320),
        "phosphorus": (25, 60),
        "potassium": (140, 280),
        "organic_carbon": (0.5, 1.0),
        "ec": (0.2, 1.0)
    },

    "Loamy Soil": {
        "ph": (6.0, 7.2),
        "nitrogen": (160, 280),
        "phosphorus": (25, 55),
        "potassium": (130, 260),
        "organic_carbon": (0.5, 1.1),
        "ec": (0.2, 0.9)
    },

    "Sandy Soil": {
        "ph": (5.5, 7.0),
        "nitrogen": (80, 180),
        "phosphorus": (15, 35),
        "potassium": (70, 160),
        "organic_carbon": (0.2, 0.5),
        "ec": (0.1, 0.7)
    },

    "Clay Soil": {
        "ph": (6.0, 7.8),
        "nitrogen": (150, 280),
        "phosphorus": (20, 50),
        "potassium": (160, 300),
        "organic_carbon": (0.4, 0.9),
        "ec": (0.3, 1.3)
    }

}


def generate_soil_data(soil_type):

    profile = soil_profiles[soil_type]

    return {

        "ph": round(
            np.random.uniform(*profile["ph"]),
            1
        ),

        "nitrogen": round(
            np.random.uniform(*profile["nitrogen"]),
            2
        ),

        "phosphorus": round(
            np.random.uniform(*profile["phosphorus"]),
            2
        ),

        "potassium": round(
            np.random.uniform(*profile["potassium"]),
            2
        ),

        "organic_carbon": round(
            np.random.uniform(*profile["organic_carbon"]),
            2
        ),

        "electrical_conductivity": round(
            np.random.uniform(*profile["ec"]),
            2
        )

    }


# ============================================================
# GENERATE CURRENT FARMER RECORDS
# ============================================================

current_records = []

history_records = []

today = datetime.now().date()

for farmer_id, farmer_name, soil_type in farmers:

    # Generate two tests for every farmer.

    first_test = generate_soil_data(soil_type)

    second_test = generate_soil_data(soil_type)

    first_date = today - timedelta(
        days=np.random.randint(100, 250)
    )

    second_date = today - timedelta(
        days=np.random.randint(1, 80)
    )

    # --------------------------------------------------------
    # Historical test 1
    # --------------------------------------------------------

    first_record = {

        "test_id": str(uuid.uuid4()),

        "farmer_id": farmer_id,

        "farmer_name": farmer_name,

        "test_date": str(first_date),

        "soil_type": soil_type,

        **first_test,

        "report_filename": "demo_soil_report_1.pdf",

        "updated_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    }

    history_records.append(first_record)

    # --------------------------------------------------------
    # Historical test 2
    # --------------------------------------------------------

    second_record = {

        "test_id": str(uuid.uuid4()),

        "farmer_id": farmer_id,

        "farmer_name": farmer_name,

        "test_date": str(second_date),

        "soil_type": soil_type,

        **second_test,

        "report_filename": "demo_soil_report_2.pdf",

        "updated_at": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    }

    history_records.append(second_record)

    # Latest test becomes current farmer record.

    current_records.append(second_record)


# ============================================================
# CREATE DATAFRAMES
# ============================================================

current_df = pd.DataFrame(
    current_records,
    columns=COLUMNS
)

history_df = pd.DataFrame(
    history_records,
    columns=COLUMNS
)


# ============================================================
# SAVE DEMONSTRATION DATA
# ============================================================

if CURRENT_FILE.exists() or HISTORY_FILE.exists():

    existing_current = (
        pd.read_csv(CURRENT_FILE)
        if CURRENT_FILE.exists()
        else pd.DataFrame()
    )

    existing_history = (
        pd.read_csv(HISTORY_FILE)
        if HISTORY_FILE.exists()
        else pd.DataFrame()
    )

    if not existing_current.empty or not existing_history.empty:

        print("\nExisting farmer data detected.")

        print(
            "Sample data was not added to avoid changing existing records."
        )

        print(
            "Back up your existing data before replacing it with demo data."
        )

        raise SystemExit


current_df.to_csv(
    CURRENT_FILE,
    index=False
)

history_df.to_csv(
    HISTORY_FILE,
    index=False
)


# ============================================================
# COMPLETION SUMMARY
# ============================================================

print("\n" + "=" * 55)

print("SMART FARMER ASSISTANCE SYSTEM")

print("SAMPLE DATA GENERATED SUCCESSFULLY")

print("=" * 55)

print(f"\nTotal Demo Farmers: {len(current_df)}")

print(f"Total Current Records: {len(current_df)}")

print(f"Total Historical Tests: {len(history_df)}")

print("\nFiles Created:")

print(f"1. {CURRENT_FILE}")

print(f"2. {HISTORY_FILE}")

print("\nDemo Farmer Records:")

print(
    current_df[
        [
            "farmer_id",
            "farmer_name",
            "soil_type",
            "ph",
            "nitrogen",
            "phosphorus",
            "potassium"
        ]
    ].to_string(index=False)
)

print("\nYou can now run your Streamlit dashboard.")

print("=" * 55)