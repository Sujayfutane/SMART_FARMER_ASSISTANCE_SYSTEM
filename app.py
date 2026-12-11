import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components

from datetime import date

# ============================================================
# PROJECT MODULE IMPORTS
# ============================================================

from modules.data_manager import (
    initialize_files,
    load_farmer_data,
    load_history,
    save_farmer_data,
    get_farmer,
    get_farmer_history
)

from modules.soil_report import process_soil_report

from modules.crop_recommendation import (
    recommend_crops,
    recommend_fruits,
    analyze_soil
)

from modules.visualization import (
    create_soil_chart,
    create_suitability_chart,
    create_cost_chart
)

from modules.language import (
    translate,
    get_language_names
)

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Smart Farmer Assistance System",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# INITIALIZE DATA
# ============================================================

initialize_files()

REQUIRED_COLUMNS = [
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
# DATA MANAGEMENT HELPERS
# ============================================================

def ensure_columns(df):

    if df is None:
        df = pd.DataFrame()

    for column in REQUIRED_COLUMNS:

        if column not in df.columns:
            df[column] = ""

    return df


def load_current_farmers():

    try:

        return ensure_columns(
            load_farmer_data()
        )

    except Exception as e:

        st.error(
            f"Unable to load farmer data: {e}"
        )

        return pd.DataFrame(
            columns=REQUIRED_COLUMNS
        )


def load_all_history():

    try:

        return ensure_columns(
            load_history()
        )

    except Exception as e:

        st.error(
            f"Unable to load soil test history: {e}"
        )

        return pd.DataFrame(
            columns=REQUIRED_COLUMNS
        )


def safe_number(value):

    try:

        if pd.isna(value) or value == "":
            return 0

        return float(value)

    except (ValueError, TypeError):

        return 0


def format_number(value, decimals=2):

    try:

        return f"{float(value):,.{decimals}f}"

    except (ValueError, TypeError):

        return "N/A"


def get_soil_data(row):

    return {

        "farmer_id": row.get(
            "farmer_id", ""
        ),

        "farmer_name": row.get(
            "farmer_name", ""
        ),

        "soil_type": row.get(
            "soil_type", ""
        ),

        "ph": safe_number(
            row.get("ph")
        ),

        "nitrogen": safe_number(
            row.get("nitrogen")
        ),

        "phosphorus": safe_number(
            row.get("phosphorus")
        ),

        "potassium": safe_number(
            row.get("potassium")
        ),

        "organic_carbon": safe_number(
            row.get("organic_carbon")
        ),

        "electrical_conductivity": safe_number(
            row.get("electrical_conductivity")
        )
    }


# ============================================================
# MULTILINGUAL TRANSLATION HELPER
# ============================================================

def tr(text):

    language = st.session_state.get(
        "application_language",
        "English"
    )

    return translate(
        text,
        language
    )


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* MAIN APPLICATION */

    .stApp {
        background-color: #f5f9f5;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1rem;
        max-width: 1450px;
    }

    /* SIDEBAR */

    section[data-testid="stSidebar"] {

        background-color: #e8f3e8;

        border-right: 1px solid #d4e5d4;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {

        color: #174d2c;
    }

    /* SECTION HEADINGS */

    .section-heading {

        color: #14532d;

        font-size: 23px;

        font-weight: 750;

        margin-top: 20px;

        margin-bottom: 15px;
    }

    /* METRIC CARDS */

    div[data-testid="stMetric"] {

        background-color: white;

        padding: 18px;

        border-radius: 12px;

        border: 1px solid #e0eadf;

        box-shadow: 0 2px 7px rgba(0,0,0,0.04);
    }

    div[data-testid="stMetricLabel"] {

        color: #52705a;

        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {

        color: #14532d;

        font-weight: 800;
    }

    /* DATAFRAMES */

    div[data-testid="stDataFrame"] {

        border-radius: 10px;

        overflow: hidden;
    }

    /* BUTTONS */

    .stButton > button {

        background-color: #238044;

        color: white;

        border-radius: 8px;

        border: none;

        padding: 8px 18px;

        font-weight: 600;
    }

    .stButton > button:hover {

        background-color: #14532d;

        color: white;
    }

    /* INFORMATION CARDS */

    .info-card {

        background-color: white;

        padding: 18px;

        border-radius: 12px;

        border-left: 5px solid #238044;

        min-height: 115px;

        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    .info-card h4 {

        color: #14532d;

        margin-top: 0;
    }

    .info-card p {

        color: #526052;

        font-size: 14px;
    }

    /* HIDE DEFAULT STREAMLIT FOOTER */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# HEADER - HTML COMPONENT
# ============================================================

components.html(
    """
    <!DOCTYPE html>

    <html>

    <head>

        <meta charset="UTF-8">

        <style>

            * {
                box-sizing: border-box;
            }

            html, body {

                margin: 0;

                padding: 0;

                width: 100%;

                font-family: Arial, sans-serif;
            }

            .main-header {

                width: 100%;

                background: linear-gradient(
                    120deg,
                    #14532d,
                    #238044
                );

                padding: 24px 18px;

                border-radius: 14px;

                text-align: center;

                box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            }

            .main-header h1 {

                color: #ffffff;

                font-size: 30px;

                font-weight: 800;

                margin: 0;

                line-height: 1.35;
            }

            .main-header p {

                color: #e7f5e9;

                font-size: 15px;

                margin: 9px 0 0;
            }

            .header-subtitle {

                color: #ffffff;

                font-size: 13px;

                margin-top: 11px;

                line-height: 1.7;
            }

        </style>

    </head>

    <body>

        <div class="main-header">

            <h1>
                🌱 SMART FARMER ASSISTANCE SYSTEM
            </h1>

            <p>
                Intelligent Soil Analysis and Agricultural
                Decision Support Platform
            </p>

            <div class="header-subtitle">

                Soil Testing |

                Crop Recommendations |

                Fruit Recommendations |

                Farmer Management

            </div>

        </div>

    </body>

    </html>
    """,

    height=155,

    scrolling=False
)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def show_page_title(title, description):

    st.markdown(
        f"""
        <div class="section-heading">
            {title}
        </div>

        <p style="color:#667566; margin-top:-10px;">
            {description}
        </p>
        """,

        unsafe_allow_html=True
    )


def get_farmer_list():

    farmers = load_current_farmers()

    if farmers.empty:
        return farmers

    farmers["farmer_id"] = (
        farmers["farmer_id"]
        .fillna("")
        .astype(str)
    )

    farmers["updated_at"] = pd.to_datetime(
        farmers["updated_at"],
        errors="coerce"
    )

    return farmers


def select_farmer():

    farmers = get_farmer_list()

    if farmers.empty:

        st.warning(
            tr("No farmer records available.")
        )

        return None

    options = (
        farmers["farmer_id"]
        .dropna()
        .unique()
        .tolist()
    )

    if not options:

        st.warning(
            "No valid Farmer IDs found."
        )

        return None

    selected_id = st.selectbox(
        tr("Select Farmer ID"),
        options
    )

    selected = farmers[
        farmers["farmer_id"] == selected_id
    ]

    if selected.empty:
        return None

    return selected.iloc[0]


def show_recommendation_table(df):

    if df is None or len(df) == 0:

        st.info(
            "No recommendations available."
        )

        return

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# SIDEBAR - MULTILINGUAL NAVIGATION
# ============================================================

PAGE_OPTIONS = [

    "Overview",

    "Upload Soil Report",

    "Soil Analysis",

    "Crop Recommendations",

    "Fruit Recommendations",

    "Farmer Records",

    "Soil Test History"
]


with st.sidebar:

    st.markdown(
        """
        <h2 style="text-align:center;">
            🌾 Farmer Portal
        </h2>

        <p style="text-align:center; color:#52705a;">
            Agricultural Intelligence
        </p>

        <hr>
        """,

        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # LANGUAGE SELECTOR
    # --------------------------------------------------------

    st.markdown(
        "### 🌐 " + tr("Select Language")
    )

    language_names = get_language_names()

    current_language = st.session_state.get(
        "application_language",
        "English"
    )

    if current_language not in language_names:
        current_language = "English"

    selected_language = st.selectbox(
        tr("Select Language"),

        language_names,

        index=language_names.index(
            current_language
        ),

        key="application_language"
    )

    st.markdown("---")

    # --------------------------------------------------------
    # TRANSLATED NAVIGATION
    # --------------------------------------------------------

    translated_pages = [
        translate(
            page_name,
            selected_language
        )
        for page_name in PAGE_OPTIONS
    ]

    selected_page_label = st.radio(
        tr("Navigation"),

        translated_pages,

        key="dashboard_navigation"
    )

    # Maintain original English page identifiers.

    page = PAGE_OPTIONS[
        translated_pages.index(
            selected_page_label
        )
    ]

    st.markdown("---")

    st.caption(
        "Smart Farmer Assistance System"
    )


# ============================================================
# 1. OVERVIEW PAGE
# ============================================================

if page == "Overview":

    show_page_title(
        "📊 " + tr("Dashboard Overview"),

        "Monitor farmer records, soil testing activity, "
        "and agricultural soil indicators."
    )

    farmers = get_farmer_list()

    history = load_all_history()

    # --------------------------------------------------------
    # KPI CALCULATIONS
    # --------------------------------------------------------

    total_farmers = (

        farmers["farmer_id"].nunique()

        if not farmers.empty

        else 0
    )

    total_tests = len(history)

    if total_tests == 0 and not farmers.empty:

        total_tests = len(farmers)

    average_ph = (

        pd.to_numeric(
            farmers["ph"],
            errors="coerce"
        ).mean()

        if not farmers.empty

        else 0
    )

    average_nitrogen = (

        pd.to_numeric(
            farmers["nitrogen"],
            errors="coerce"
        ).mean()

        if not farmers.empty

        else 0
    )

    # --------------------------------------------------------
    # METRIC CARDS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        + tr("Key Performance Indicators")
        + '</div>',

        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "👨‍🌾 " + tr("Total Farmers"),
            f"{total_farmers:,}"
        )

    with col2:

        st.metric(
            "🧪 " + tr("Total Soil Tests"),
            f"{total_tests:,}"
        )

    with col3:

        st.metric(
            "⚗️ " + tr("Average Soil pH"),
            format_number(average_ph)
        )

    with col4:

        st.metric(
            "🌿 " + tr("Average Nitrogen"),
            format_number(average_nitrogen)
        )

    st.markdown("---")

    # --------------------------------------------------------
    # RECENT FARMER RECORDS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        + tr("Recent Farmer Records")
        + '</div>',

        unsafe_allow_html=True
    )

    if farmers.empty:

        st.info(
            tr("No farmer records available.")
        )

    else:

        recent_farmers = farmers.copy()

        recent_farmers = recent_farmers.sort_values(
            by="updated_at",
            ascending=False,
            na_position="last"
        )

        display_columns = [

            "farmer_id",

            "farmer_name",

            "test_date",

            "soil_type",

            "ph",

            "nitrogen",

            "phosphorus",

            "potassium"
        ]

        recent_farmers = recent_farmers[
            display_columns
        ].head(10)

        recent_farmers.columns = [

            tr("Farmer ID"),

            tr("Farmer Name"),

            tr("Soil Test Date"),

            tr("Soil Type"),

            "pH",

            "Nitrogen",

            "Phosphorus",

            "Potassium"
        ]

        st.dataframe(
            recent_farmers,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    # --------------------------------------------------------
    # SOIL TYPE DISTRIBUTION
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        + tr("Soil Type Distribution")
        + '</div>',

        unsafe_allow_html=True
    )

    if not farmers.empty:

        soil_data = (

            farmers["soil_type"]
            .fillna("Unknown")
            .replace("", "Unknown")
        )

        soil_distribution = (
            soil_data.value_counts()
            .reset_index()
        )

        soil_distribution.columns = [

            "Soil Type",

            "Number of Farmers"
        ]

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            fig = px.pie(

                soil_distribution,

                names="Soil Type",

                values="Number of Farmers",

                hole=0.45,

                title="Farmer Distribution by Soil Type"
            )

            fig.update_layout(
                height=370,
                margin=dict(
                    t=50,
                    b=20,
                    l=20,
                    r=20
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with chart_col2:

            fig = px.bar(

                soil_distribution,

                x="Soil Type",

                y="Number of Farmers",

                title="Soil Type Count",

                text="Number of Farmers"
            )

            fig.update_layout(

                height=370,

                xaxis_title="Soil Type",

                yaxis_title="Farmers",

                margin=dict(
                    t=50,
                    b=30,
                    l=20,
                    r=20
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    else:

        st.info(
            "Soil distribution will appear after data is added."
        )

    st.markdown("---")

    # --------------------------------------------------------
    # SOIL PARAMETER ANALYSIS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        + tr("Average Soil Parameters")
        + '</div>',

        unsafe_allow_html=True
    )

    if not farmers.empty:

        parameters = [

            "ph",

            "nitrogen",

            "phosphorus",

            "potassium",

            "organic_carbon",

            "electrical_conductivity"
        ]

        averages = {}

        for parameter in parameters:

            averages[parameter] = pd.to_numeric(

                farmers[parameter],

                errors="coerce"

            ).mean()

        parameter_df = pd.DataFrame({

            "Soil Parameter": [

                "pH",

                "Nitrogen",

                "Phosphorus",

                "Potassium",

                "Organic Carbon",

                "Electrical Conductivity"
            ],

            "Average Value": [

                averages["ph"],

                averages["nitrogen"],

                averages["phosphorus"],

                averages["potassium"],

                averages["organic_carbon"],

                averages["electrical_conductivity"]
            ]
        })

        fig = px.bar(

            parameter_df,

            x="Soil Parameter",

            y="Average Value",

            text_auto=".2f",

            title="Average Soil Nutrient Profile"
        )

        fig.update_layout(

            height=400,

            margin=dict(
                t=50,
                b=30,
                l=20,
                r=20
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Soil parameter analysis is not available yet."
        )

    st.markdown("---")

        # --------------------------------------------------------
    # FEATURE CARDS
    # --------------------------------------------------------

    st.markdown(
        '<div class="section-heading">'
        + tr("System Features")
        + '</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            """
<div class="info-card">
    <h4>🧪 Soil Analysis</h4>
    <p>
        Upload soil reports and analyze
        important soil properties.
    </p>
</div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            """
<div class="info-card">
    <h4>🌾 Crop Recommendations</h4>
    <p>
        Identify potentially suitable crops
        using soil characteristics.
    </p>
</div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            """
<div class="info-card">
    <h4>🍎 Fruit Recommendations</h4>
    <p>
        Explore fruit plants based on
        the available soil information.
    </p>
</div>
            """,
            unsafe_allow_html=True
        )

# ============================================================
# 2. UPLOAD SOIL REPORT
# ============================================================

elif page == "Upload Soil Report":

    show_page_title(

        "📄 " + tr("Upload Soil Report"),

        "Upload a PDF, CSV, or Excel soil report."
    )

    farmer_id = st.text_input(

        tr("Farmer ID"),

        placeholder="Enter unique Farmer ID"
    )

    farmer_name = st.text_input(

        tr("Farmer Name"),

        placeholder="Enter farmer name"
    )

    col1, col2 = st.columns(2)

    with col1:

        test_date = st.date_input(

            tr("Soil Test Date"),

            value=date.today()
        )

    with col2:

        soil_type = st.selectbox(

            tr("Soil Type"),

            [

                "Unknown",

                "Alluvial",

                "Black",

                "Red",

                "Laterite",

                "Sandy",

                "Clay",

                "Loamy",

                "Other"
            ]
        )

    uploaded_file = st.file_uploader(

        tr("Upload Soil Testing Report"),

        type=[
            "pdf",
            "csv",
            "xlsx",
            "xls"
        ]
    )

    if uploaded_file is not None:

        signature = (

            uploaded_file.name,

            uploaded_file.size
        )

        if st.session_state.get(
            "upload_signature"
        ) != signature:

            st.session_state[
                "upload_signature"
            ] = signature

            st.session_state.pop(
                "extracted_soil",
                None
            )

            st.session_state.pop(
                "extraction_error",
                None
            )

        if "extracted_soil" not in st.session_state:

            try:

                with st.spinner(
                    "Extracting soil report data..."
                ):

                    extracted = process_soil_report(
                        uploaded_file
                    )

                if not isinstance(extracted, dict):

                    raise ValueError(
                        "The report extractor did not return valid data."
                    )

                st.session_state[
                    "extracted_soil"
                ] = extracted

            except Exception as e:

                st.session_state[
                    "extraction_error"
                ] = str(e)

        if "extraction_error" in st.session_state:

            st.error(

                "Unable to extract the report: "

                + st.session_state[
                    "extraction_error"
                ]
            )

        elif "extracted_soil" in st.session_state:

            extracted = st.session_state[
                "extracted_soil"
            ]

            st.success(
                "Report processed. Review the extracted values."
            )

            st.markdown(
                "### Review Soil Parameters"
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                ph = st.number_input(

                    "Soil pH",

                    min_value=0.0,

                    max_value=14.0,

                    value=safe_number(
                        extracted.get("ph")
                    ),

                    key="soil_ph"
                )

                nitrogen = st.number_input(

                    "Nitrogen",

                    min_value=0.0,

                    value=safe_number(
                        extracted.get("nitrogen")
                    ),

                    key="soil_nitrogen"
                )

            with col2:

                phosphorus = st.number_input(

                    "Phosphorus",

                    min_value=0.0,

                    value=safe_number(
                        extracted.get("phosphorus")
                    ),

                    key="soil_phosphorus"
                )

                potassium = st.number_input(

                    "Potassium",

                    min_value=0.0,

                    value=safe_number(
                        extracted.get("potassium")
                    ),

                    key="soil_potassium"
                )

            with col3:

                organic_carbon = st.number_input(

                    "Organic Carbon",

                    min_value=0.0,

                    value=safe_number(
                        extracted.get("organic_carbon")
                    ),

                    key="soil_organic_carbon"
                )

                electrical_conductivity = st.number_input(

                    "Electrical Conductivity",

                    min_value=0.0,

                    value=safe_number(
                        extracted.get(
                            "electrical_conductivity"
                        )
                    ),

                    key="soil_ec"
                )

            # ------------------------------------------------
            # SAVE SOIL RECORD
            # ------------------------------------------------

            if st.button(

                "💾 " + tr("Save Farmer Soil Record"),

                use_container_width=True
            ):

                if not farmer_id.strip() or not farmer_name.strip():

                    st.error(
                        "Please enter both Farmer ID and Farmer Name."
                    )

                else:

                    record = {

                        "farmer_id": farmer_id.strip(),

                        "farmer_name": farmer_name.strip(),

                        "test_date": str(test_date),

                        "soil_type": soil_type,

                        "ph": ph,

                        "nitrogen": nitrogen,

                        "phosphorus": phosphorus,

                        "potassium": potassium,

                        "organic_carbon": organic_carbon,

                        "electrical_conductivity":
                            electrical_conductivity,

                        "report_filename": uploaded_file.name
                    }

                    try:

                        save_farmer_data(record)

                        st.success(
                            "Farmer soil record saved successfully!"
                        )

                        st.session_state.pop(
                            "extracted_soil",
                            None
                        )

                        st.session_state.pop(
                            "upload_signature",
                            None
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Unable to save record: {e}"
                        )


# ============================================================
# 3. SOIL ANALYSIS
# ============================================================

elif page == "Soil Analysis":

    show_page_title(

        "🧪 " + tr("Soil Analysis"),

        "Examine the soil properties of registered farmers."
    )

    farmer = select_farmer()

    if farmer is not None:

        soil_data = get_soil_data(farmer)

        st.subheader(
            f"Farmer: {soil_data['farmer_name']}"
        )

        st.caption(
            f"Farmer ID: {soil_data['farmer_id']}"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Soil pH",
            format_number(
                soil_data["ph"]
            )
        )

        col2.metric(
            "Nitrogen",
            format_number(
                soil_data["nitrogen"]
            )
        )

        col3.metric(
            "Phosphorus",
            format_number(
                soil_data["phosphorus"]
            )
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Potassium",
            format_number(
                soil_data["potassium"]
            )
        )

        col2.metric(
            "Organic Carbon",
            format_number(
                soil_data["organic_carbon"]
            )
        )

        col3.metric(
            "Electrical Conductivity",
            format_number(
                soil_data["electrical_conductivity"]
            )
        )

        st.markdown("---")

        st.subheader(
            "Soil Parameter Visualization"
        )

        try:

            chart = create_soil_chart(
                soil_data
            )

            if chart is not None:

                st.plotly_chart(
                    chart,
                    use_container_width=True
                )

        except Exception as e:

            st.warning(
                f"Soil chart unavailable: {e}"
            )

        st.subheader(
            "Soil Analysis Report"
        )

        try:

            analysis = analyze_soil(
                soil_data
            )

            if isinstance(
                analysis,
                (list, tuple)
            ):

                for item in analysis:

                    st.write("•", item)

            else:

                st.write(analysis)

        except Exception as e:

            st.warning(
                f"Soil analysis could not be generated: {e}"
            )


# ============================================================
# 4. CROP RECOMMENDATIONS
# ============================================================

elif page == "Crop Recommendations":

    show_page_title(

        "🌾 " + tr("Crop Recommendations"),

        "Explore crops based on the farmer's soil characteristics."
    )

    farmer = select_farmer()

    if farmer is not None:

        soil_data = get_soil_data(
            farmer
        )

        st.info(

            f"Recommendations for "
            f"{soil_data['farmer_name']} "
            f"({soil_data['farmer_id']})"
        )

        try:

            recommendations = recommend_crops(
                soil_data
            )

            if recommendations is not None:

                st.subheader(
                    "Recommended Crops"
                )

                show_recommendation_table(
                    recommendations
                )

                if isinstance(
                    recommendations,
                    pd.DataFrame
                ):

                    col1, col2 = st.columns(2)

                    with col1:

                        try:

                            fig = create_suitability_chart(

                                recommendations,

                                "Crop Suitability"
                            )

                            if fig is not None:

                                st.plotly_chart(
                                    fig,
                                    use_container_width=True
                                )

                        except Exception:
                            pass

                    with col2:

                        try:

                            fig = create_cost_chart(
                                recommendations
                            )

                            if fig is not None:

                                st.plotly_chart(
                                    fig,
                                    use_container_width=True
                                )

                        except Exception:
                            pass

        except Exception as e:

            st.error(
                f"Unable to generate crop recommendations: {e}"
            )


# ============================================================
# 5. FRUIT RECOMMENDATIONS
# ============================================================

elif page == "Fruit Recommendations":

    show_page_title(

        "🍎 " + tr("Fruit Recommendations"),

        "Explore fruit plants suitable for the available soil profile."
    )

    farmer = select_farmer()

    if farmer is not None:

        soil_data = get_soil_data(
            farmer
        )

        st.info(
            f"Recommendations for {soil_data['farmer_name']}"
        )

        try:

            recommendations = recommend_fruits(
                soil_data
            )

            if recommendations is not None:

                st.subheader(
                    "Recommended Fruit Plants"
                )

                show_recommendation_table(
                    recommendations
                )

                if isinstance(
                    recommendations,
                    pd.DataFrame
                ):

                    col1, col2 = st.columns(2)

                    with col1:

                        try:

                            fig = create_suitability_chart(

                                recommendations,

                                "Fruit Plant Suitability"
                            )

                            if fig is not None:

                                st.plotly_chart(
                                    fig,
                                    use_container_width=True
                                )

                        except Exception:
                            pass

                    with col2:

                        try:

                            fig = create_cost_chart(
                                recommendations
                            )

                            if fig is not None:

                                st.plotly_chart(
                                    fig,
                                    use_container_width=True
                                )

                        except Exception:
                            pass

        except Exception as e:

            st.error(
                f"Unable to generate fruit recommendations: {e}"
            )


# ============================================================
# 6. FARMER RECORDS
# ============================================================

elif page == "Farmer Records":

    show_page_title(

        "👨‍🌾 " + tr("Farmer Records"),

        "View, search, and download registered farmer records."
    )

    farmers = get_farmer_list()

    if farmers.empty:

        st.info(
            tr("No farmer records available.")
        )

    else:

        search = st.text_input(

            tr("Search Farmer ID or Farmer Name")
        )

        filtered = farmers.copy()

        if search:

            filtered = filtered[

                filtered["farmer_id"]
                .astype(str)
                .str.contains(
                    search,
                    case=False,
                    na=False
                )

                |

                filtered["farmer_name"]
                .astype(str)
                .str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(

            "⬇️ " + tr("Download Farmer Records"),

            data=csv_data,

            file_name="farmer_records.csv",

            mime="text/csv"
        )


# ============================================================
# 7. SOIL TEST HISTORY
# ============================================================

elif page == "Soil Test History":

    show_page_title(

        "📚 " + tr("Soil Test History"),

        "Review historical soil tests for registered farmers."
    )

    history = load_all_history()

    if history.empty:

        st.info(
            "No historical soil tests available."
        )

    else:

        farmer_options = (

            ["All Farmers"]

            +

            sorted(

                history["farmer_id"]

                .dropna()

                .astype(str)

                .unique()

                .tolist()
            )
        )

        selected_farmer = st.selectbox(

            "Filter by Farmer ID",

            farmer_options
        )

        filtered_history = history.copy()

        if selected_farmer != "All Farmers":

            filtered_history = filtered_history[

                filtered_history["farmer_id"].astype(str)

                == selected_farmer
            ]

        if "test_date" in filtered_history.columns:

            filtered_history["test_date"] = pd.to_datetime(

                filtered_history["test_date"],

                errors="coerce"
            )

            filtered_history = filtered_history.sort_values(

                "test_date",

                ascending=False,

                na_position="last"
            )

        st.dataframe(

            filtered_history,

            use_container_width=True,

            hide_index=True
        )

        csv_data = filtered_history.to_csv(

            index=False

        ).encode("utf-8")

        st.download_button(

            "⬇️ " + tr("Download Soil Test History"),

            data=csv_data,

            file_name="soil_test_history.csv",

            mime="text/csv"
        )


# ============================================================
# FOOTER - HTML COMPONENT
# ============================================================

components.html(
    """
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">

<style>

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    font-family: Arial, sans-serif;
}

.footer-container {
    width: 100%;
    padding: 20px 10px 15px;
    border-top: 1px solid #d5e5d5;
    border-radius: 10px;
    text-align: center;
    background: linear-gradient(
        180deg,
        #ffffff,
        #f0f7f0
    );
}

.footer-title {
    color: #14532d;
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 7px;
}

.footer-text {
    color: #657565;
    font-size: 12px;
    margin: 5px 0;
    line-height: 1.6;
}

.footer-features {
    color: #238044;
    font-size: 12px;
    font-weight: 600;
    margin: 8px 0;
    line-height: 1.7;
}

</style>
</head>

<body>

<div class="footer-container">

    <div class="footer-title">
        🌱 Smart Farmer Assistance System
    </div>

    <div class="footer-text">
        Intelligent Agricultural Decision Support Platform
    </div>

    <div class="footer-features">
        Soil Analysis |
        Crop Recommendations |
        Fruit Recommendations |
        Farmer Management
    </div>

    <div class="footer-text">
        Developed using Python, Streamlit, Pandas and Plotly
    </div>

    <div class="footer-text">
        © 2026 Smart Farmer Assistance System
    </div>

</div>

</body>
</html>
    """,
    height=165,
    scrolling=False
)