
import streamlit as st
from backend import load_data_from_database
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Gujarat Air Quality Dashboard",
    page_icon="🌍",
    layout="wide"
)


# ==================================================
# 2. LOAD DATA FROM SQLITE THROUGH BACKEND
# ==================================================

@st.cache_data
def load_data():
    return load_data_from_database()


cleaned_data = load_data()


# ==================================================
# 3. DASHBOARD TITLE
# ==================================================

st.title("🌍 Gujarat Air Quality Monitoring System")

st.write(
    "An interactive dashboard to explore "
    "air quality data across Gujarat."
)


# ==================================================
# 4. DATASET OVERVIEW
# ==================================================

st.divider()

st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(cleaned_data))
col2.metric("Total Cities", cleaned_data["city"].nunique())
col3.metric("Monitoring Stations", cleaned_data["station"].nunique())


# ==================================================
# 5. EXPLORE AIR QUALITY BY CITY
# ==================================================

st.divider()

st.header("Explore Air Quality by City")

city_list = sorted(
    cleaned_data["city"].dropna().unique()
)

selected_city = st.selectbox(
    "Select a City",
    city_list
)

city_data = cleaned_data[
    cleaned_data["city"] == selected_city
]

st.subheader(f"Air Quality Records - {selected_city}")

st.dataframe(city_data)


# ==================================================
# 6. EXPLORE POLLUTANT LEVELS
# ==================================================

st.divider()

st.header("Explore Pollutant Levels")

pollutant_list = sorted(
    city_data["pollutant_id"].dropna().unique()
)

if pollutant_list:

    selected_pollutant = st.selectbox(
        "Select a Pollutant",
        pollutant_list
    )

    pollutant_data = city_data[
        city_data["pollutant_id"] == selected_pollutant
    ]

    st.subheader(
        f"{selected_pollutant} Readings in {selected_city}"
    )


    st.subheader("Pollutant Statistics")

    col1, col2, col3, col4 = st.columns(4)

    available_readings = pollutant_data["pollutant_avg"].dropna()

    if not available_readings.empty:
        col1.metric("Average", round(available_readings.mean(), 2))
        col2.metric("Maximum", round(available_readings.max(), 2))
        col3.metric("Minimum", round(available_readings.min(), 2))
        col4.metric("Available Readings", len(available_readings))
    else:
        st.info("No pollutant readings available.")


    st.dataframe(
        pollutant_data[
            ["city", "station", "pollutant_id", "pollutant_avg"]
        ]
    )

    st.subheader("Pollutant Concentration by Station")

    chart_data = pollutant_data[
        ["station", "pollutant_avg"]
    ].dropna()

    chart_data = chart_data.set_index("station")

    st.bar_chart(
        chart_data,
        horizontal=True,
        x_label="Average Pollutant Concentration",
        y_label="Monitoring Station"
    )

    st.divider()

    st.subheader("City-wise Pollutant Comparison")

    comparison_data = cleaned_data[
        cleaned_data["pollutant_id"] == selected_pollutant
    ]

    city_comparison = (
        comparison_data
        .groupby("city")["pollutant_avg"]
        .mean()
        .dropna()
        .sort_values(ascending=False)
        .reset_index()
    )

    city_comparison = city_comparison.set_index("city")

    st.bar_chart(
        city_comparison,
        horizontal=True,
        x_label="Average Pollutant Concentration",
        y_label="City"
    )


else:
    st.info("No pollutant readings available for this city.")





# ==================================================
# 7. DETAILED ANALYSIS VISUALIZATIONS
# ==================================================

st.divider()

st.header("Detailed Analysis Visualizations")

with st.expander("View All Analysis Charts"):

    col1, col2 = st.columns(2)

    with col1:
        st.image(
            str(BASE_DIR / "pollutant_Average_chart.png"),
            caption="Pollutant Average Analysis"
        )

        st.image(
            str(BASE_DIR / "city_pm10_comparison.png"),
            caption="City-wise PM10 Comparison"
        )

        st.image(
            str(BASE_DIR / "top_three_cities_by_pollutant.png"),
            caption="Top Three Cities by Pollutant"
        )

        st.image(
            str(BASE_DIR / "pollutant_concentration_range.png"),
            caption="Pollutant Concentration Range"
        )

        st.image(
            str(BASE_DIR / "pollutant_data_availability.png"),
            caption="Pollutant Data Availability"
        )

    with col2:
        st.image(
            str(BASE_DIR / "city_pm25_comparison.png"),
            caption="City-wise PM2.5 Comparison"
        )

        st.image(
            str(BASE_DIR / "pm10_pm25_comparison.png"),
            caption="PM10 and PM2.5 Comparison"
        )

        st.image(
            str(BASE_DIR / "city_all_pollutants_comparison,2.png"),
            caption="All Pollutants City Comparison"
        )

        st.image(
            str(BASE_DIR / "bottom_three_cities_by_pollutant.png"),
            caption="Bottom Three Cities by Pollutant"
        )



# ==================================================
# 7. DATASET PREVIEW
# ==================================================

st.divider()

st.header("Dataset Preview")

st.dataframe(cleaned_data.head())


# ==================================================
# 8. ABOUT THE PROJECT
# ==================================================

st.divider()

st.header("About the Project")

st.write(
    """
    This project analyzes air pollution data across
    different cities of Gujarat.

    It provides pollutant statistics, city-wise comparisons,
    and graphical visualizations.
    """
)
