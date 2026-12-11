import pandas as pd


# ============================================================
# CROP AND FRUIT DATABASE
# ============================================================

PLANT_DATABASE = [

    # ---------------- FIELD CROPS ----------------

    {
        "name": "Rice",
        "category": "Crop",
        "ph_min": 5.0,
        "ph_max": 7.0,
        "nitrogen": 100,
        "phosphorus": 40,
        "potassium": 40,
        "duration": "120-150 days",
        "cost": 45000,
        "yield": "4-6 tonnes/ha",
        "season": "Kharif",
        "description": "Suitable for regions with adequate water availability."
    },

    {
        "name": "Wheat",
        "category": "Crop",
        "ph_min": 6.0,
        "ph_max": 7.5,
        "nitrogen": 120,
        "phosphorus": 60,
        "potassium": 40,
        "duration": "110-130 days",
        "cost": 35000,
        "yield": "3-5 tonnes/ha",
        "season": "Rabi",
        "description": "Suitable for well-drained soil and cooler growing conditions."
    },

    {
        "name": "Maize",
        "category": "Crop",
        "ph_min": 5.5,
        "ph_max": 7.5,
        "nitrogen": 120,
        "phosphorus": 60,
        "potassium": 40,
        "duration": "90-120 days",
        "cost": 40000,
        "yield": "4-7 tonnes/ha",
        "season": "Kharif / Rabi",
        "description": "Can grow in several soil types with proper drainage."
    },

    {
        "name": "Soybean",
        "category": "Crop",
        "ph_min": 6.0,
        "ph_max": 7.5,
        "nitrogen": 30,
        "phosphorus": 60,
        "potassium": 40,
        "duration": "90-110 days",
        "cost": 30000,
        "yield": "1.5-2.5 tonnes/ha",
        "season": "Kharif",
        "description": "A useful oilseed and pulse crop."
    },

    {
        "name": "Chickpea",
        "category": "Crop",
        "ph_min": 6.0,
        "ph_max": 8.0,
        "nitrogen": 20,
        "phosphorus": 40,
        "potassium": 20,
        "duration": "100-120 days",
        "cost": 28000,
        "yield": "1-2 tonnes/ha",
        "season": "Rabi",
        "description": "Suitable for relatively dry growing conditions."
    },

    {
        "name": "Groundnut",
        "category": "Crop",
        "ph_min": 5.5,
        "ph_max": 7.0,
        "nitrogen": 25,
        "phosphorus": 50,
        "potassium": 50,
        "duration": "100-130 days",
        "cost": 38000,
        "yield": "1.5-2.5 tonnes/ha",
        "season": "Kharif",
        "description": "Prefers loose, well-drained soil."
    },

    {
        "name": "Sugarcane",
        "category": "Crop",
        "ph_min": 6.0,
        "ph_max": 7.5,
        "nitrogen": 150,
        "phosphorus": 60,
        "potassium": 60,
        "duration": "10-14 months",
        "cost": 110000,
        "yield": "70-100 tonnes/ha",
        "season": "Annual / Seasonal",
        "description": "Requires a long growing period and substantial water."
    },

    {
        "name": "Tomato",
        "category": "Crop",
        "ph_min": 5.5,
        "ph_max": 7.0,
        "nitrogen": 100,
        "phosphorus": 50,
        "potassium": 50,
        "duration": "90-120 days",
        "cost": 85000,
        "yield": "25-50 tonnes/ha",
        "season": "Season dependent",
        "description": "Requires good drainage and careful crop management."
    },

    # ---------------- FRUIT PLANTS ----------------

    {
        "name": "Mango",
        "category": "Fruit",
        "ph_min": 5.5,
        "ph_max": 7.5,
        "nitrogen": 100,
        "phosphorus": 50,
        "potassium": 100,
        "duration": "3-5 years to initial bearing",
        "cost": 150000,
        "yield": "5-10 tonnes/ha after establishment",
        "season": "Perennial",
        "description": "A long-term fruit crop suitable for tropical and subtropical regions."
    },

    {
        "name": "Guava",
        "category": "Fruit",
        "ph_min": 5.0,
        "ph_max": 7.5,
        "nitrogen": 100,
        "phosphorus": 50,
        "potassium": 100,
        "duration": "2-3 years to initial bearing",
        "cost": 100000,
        "yield": "10-20 tonnes/ha after establishment",
        "season": "Perennial",
        "description": "Can grow in a range of soil conditions with suitable drainage."
    },

    {
        "name": "Pomegranate",
        "category": "Fruit",
        "ph_min": 5.5,
        "ph_max": 7.5,
        "nitrogen": 100,
        "phosphorus": 50,
        "potassium": 100,
        "duration": "2-3 years to initial bearing",
        "cost": 180000,
        "yield": "8-15 tonnes/ha after establishment",
        "season": "Perennial",
        "description": "Suitable for relatively dry climates and well-drained soils."
    },

    {
        "name": "Papaya",
        "category": "Fruit",
        "ph_min": 5.5,
        "ph_max": 7.0,
        "nitrogen": 150,
        "phosphorus": 60,
        "potassium": 150,
        "duration": "9-12 months to first harvest",
        "cost": 120000,
        "yield": "40-60 tonnes/ha",
        "season": "Perennial",
        "description": "Requires warm conditions and good soil drainage."
    },

    {
        "name": "Banana",
        "category": "Fruit",
        "ph_min": 5.5,
        "ph_max": 7.5,
        "nitrogen": 200,
        "phosphorus": 60,
        "potassium": 200,
        "duration": "11-15 months",
        "cost": 160000,
        "yield": "30-50 tonnes/ha",
        "season": "Perennial",
        "description": "Requires adequate irrigation and nutrient management."
    }
]


# ============================================================
# SOIL SUITABILITY CALCULATION
# ============================================================

def calculate_ph_score(ph, ph_min, ph_max):

    if ph is None:
        return 50

    if ph_min <= ph <= ph_max:
        return 100

    distance = min(
        abs(ph - ph_min),
        abs(ph - ph_max)
    )

    return max(0, 100 - distance * 20)


def calculate_nutrient_score(value, required):

    if value is None:
        return 50

    if required <= 0:
        return 100

    ratio = value / required

    if ratio >= 1:
        return 100

    return max(0, ratio * 100)


# ============================================================
# RECOMMENDATION ENGINE
# ============================================================

def recommend_plants(soil_data, category=None):

    recommendations = []

    for plant in PLANT_DATABASE:

        if category and plant["category"] != category:
            continue

        ph_score = calculate_ph_score(
            soil_data.get("ph"),
            plant["ph_min"],
            plant["ph_max"]
        )

        nitrogen_score = calculate_nutrient_score(
            soil_data.get("nitrogen"),
            plant["nitrogen"]
        )

        phosphorus_score = calculate_nutrient_score(
            soil_data.get("phosphorus"),
            plant["phosphorus"]
        )

        potassium_score = calculate_nutrient_score(
            soil_data.get("potassium"),
            plant["potassium"]
        )

        final_score = (
            ph_score * 0.40
            + nitrogen_score * 0.20
            + phosphorus_score * 0.20
            + potassium_score * 0.20
        )

        result = plant.copy()

        result["suitability_score"] = round(
            final_score,
            2
        )

        result["suitability"] = (
            "Highly Suitable"
            if final_score >= 80
            else "Moderately Suitable"
            if final_score >= 60
            else "Less Suitable"
        )

        recommendations.append(result)

    recommendations.sort(
        key=lambda x: x["suitability_score"],
        reverse=True
    )

    return pd.DataFrame(recommendations)


# ============================================================
# SEPARATE CROP RECOMMENDATIONS
# ============================================================

def recommend_crops(soil_data):

    return recommend_plants(
        soil_data,
        category="Crop"
    )


# ============================================================
# SEPARATE FRUIT RECOMMENDATIONS
# ============================================================

def recommend_fruits(soil_data):

    return recommend_plants(
        soil_data,
        category="Fruit"
    )


# ============================================================
# SOIL ANALYSIS
# ============================================================

def analyze_soil(soil_data):

    analysis = []

    ph = soil_data.get("ph")
    nitrogen = soil_data.get("nitrogen")
    phosphorus = soil_data.get("phosphorus")
    potassium = soil_data.get("potassium")
    organic_carbon = soil_data.get("organic_carbon")
    ec = soil_data.get("electrical_conductivity")

    # pH analysis

    if ph is not None:

        if ph < 6.0:
            analysis.append(
                "Soil is acidic. Consider soil-test-based liming recommendations."
            )

        elif ph <= 7.5:
            analysis.append(
                "Soil pH is within a generally favourable range for many crops."
            )

        else:
            analysis.append(
                "Soil is alkaline. Check nutrient availability and soil amendments."
            )

    # Nitrogen analysis

    if nitrogen is not None:

        if nitrogen < 50:
            analysis.append(
                "Nitrogen value is relatively low. Review nitrogen management."
            )

        else:
            analysis.append(
                "Nitrogen value should be evaluated against local soil-test ratings."
            )

    # Phosphorus analysis

    if phosphorus is not None:

        if phosphorus < 20:
            analysis.append(
                "Phosphorus value is relatively low. Consider a soil-test-based plan."
            )

        else:
            analysis.append(
                "Phosphorus value should be evaluated using the laboratory's rating."
            )

    # Potassium analysis

    if potassium is not None:

        if potassium < 50:
            analysis.append(
                "Potassium value is relatively low. Review potassium requirements."
            )

        else:
            analysis.append(
                "Potassium value should be evaluated using the laboratory's rating."
            )

    # Organic carbon

    if organic_carbon is not None:

        if organic_carbon < 0.5:
            analysis.append(
                "Organic carbon is relatively low. Consider suitable organic matter management."
            )

        else:
            analysis.append(
                "Organic carbon should be assessed against local soil-test standards."
            )

    # Electrical conductivity

    if ec is not None:

        if ec > 2:
            analysis.append(
                "Electrical conductivity is elevated. Check soil salinity risk."
            )

        else:
            analysis.append(
                "Electrical conductivity is within a commonly acceptable range."
            )

    if not analysis:

        analysis.append(
            "Insufficient soil information for detailed analysis."
        )

    return analysis