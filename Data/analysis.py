import pandas as pd


# Function to calculate pollutant-wise statistics
def pollutant_statistics(cleaned_data):

    pollutant_stats = cleaned_data.groupby(
        "pollutant_id"
    )["pollutant_avg"].describe()

    return pollutant_stats


# Function to calculate city-wise pollutant averages
def city_pollutant_statistics(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    return city_stats


# Function to find top 3 cities for each pollutant
def top_three_cities(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    top_three = {}

    for pollutant in city_stats.columns:

        top_three[pollutant] = (
            city_stats[pollutant]
            .sort_values(ascending=False)
            .head(3)
        )

    return top_three



# Function to find bottom 3 cities for each pollutant
def bottom_three_cities(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    bottom_three = {}

    for pollutant in city_stats.columns:

        bottom_three[pollutant] = (
            city_stats[pollutant]
            .sort_values(ascending=True)
            .head(3)
        )

    return bottom_three


# Function to calculate pollutant concentration range across cities
def pollutant_concentration_range(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    pollutant_range = (
        city_stats.max() - city_stats.min()
    )

    pollutant_range = pollutant_range.sort_values(
        ascending=False
    )

    return pollutant_range


# Function to calculate pollutant-wise data availability
def pollutant_data_availability(cleaned_data):

    pollutant_availability = cleaned_data.groupby(
        "pollutant_id"
    )["pollutant_avg"].agg(
        Total_Records="size",
        Available_Records="count"
    )

    pollutant_availability["Missing_Records"] = (
        pollutant_availability["Total_Records"]
        - pollutant_availability["Available_Records"]
    )

    pollutant_availability["Availability_Percentage"] = (
        pollutant_availability["Available_Records"]
        / pollutant_availability["Total_Records"]
    ) * 100

    return pollutant_availability


if __name__ == "__main__":
    pass