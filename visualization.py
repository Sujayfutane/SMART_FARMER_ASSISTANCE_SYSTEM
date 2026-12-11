import plotly.express as px
import plotly.graph_objects as go
import pandas as pd


# ============================================================
# SOIL NUTRIENT CHART
# ============================================================

def create_soil_chart(soil_data):

    parameters = [
        "Nitrogen",
        "Phosphorus",
        "Potassium",
        "Organic Carbon"
    ]

    values = [
        soil_data.get("nitrogen"),
        soil_data.get("phosphorus"),
        soil_data.get("potassium"),
        soil_data.get("organic_carbon")
    ]

    valid = [
        (name, value)
        for name, value in zip(parameters, values)
        if value is not None
    ]

    if not valid:
        return None

    names, numbers = zip(*valid)

    fig = px.bar(
        x=list(names),
        y=list(numbers),
        text=list(numbers),
        labels={
            "x": "Soil Parameters",
            "y": "Reported Value"
        },
        title="Soil Nutrient Analysis"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    return fig


# ============================================================
# SUITABILITY CHART
# ============================================================

def create_suitability_chart(df, title):

    if df is None or df.empty:
        return None

    fig = px.bar(
        df,
        x="name",
        y="suitability_score",
        color="suitability",
        text="suitability_score",
        title=title,
        labels={
            "name": "Plant",
            "suitability_score": "Suitability Score"
        }
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        template="plotly_white",
        height=450,
        xaxis_title="Plant",
        yaxis_title="Suitability Score"
    )

    fig.update_yaxes(
        range=[0, 110]
    )

    return fig


# ============================================================
# COST COMPARISON
# ============================================================

def create_cost_chart(df):

    if df is None or df.empty:
        return None

    fig = px.bar(
        df,
        x="name",
        y="cost",
        color="category",
        title="Estimated Cultivation Cost Comparison",
        labels={
            "name": "Plant",
            "cost": "Indicative Cost (INR/ha)"
        }
    )

    fig.update_layout(
        template="plotly_white",
        height=450
    )

    return fig