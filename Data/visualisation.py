import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as pyplot


# Function to create pollutant-wise average concentration chart
def plot_pollutant_average(cleaned_data):

    pollutant_mean = cleaned_data.groupby(
        "pollutant_id"
    )["pollutant_avg"].mean()

    pyplot.figure(figsize=(10, 6))

    pyplot.bar(
        pollutant_mean.index,
        pollutant_mean.values
    )

    pyplot.title("Average Concentration of Pollutants in Gujarat")
    pyplot.xlabel("Pollutant")
    pyplot.ylabel("Average Concentration")

    pyplot.tight_layout()

    pyplot.savefig(
        "pollutant_average_chart.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()


# Function to create city-wise PM10 comparison chart
def plot_city_pm10(cleaned_data):

    pm10_data = cleaned_data[
        cleaned_data["pollutant_id"] == "PM10"
    ]

    city_pm10_mean = pm10_data.groupby(
        "city"
    )["pollutant_avg"].mean()

    pyplot.figure(figsize=(12, 6))

    pyplot.bar(
        city_pm10_mean.index,
        city_pm10_mean.values
    )

    pyplot.title("City-wise PM10 Average Concentration in Gujarat")
    pyplot.xlabel("City")
    pyplot.ylabel("PM10 Average Concentration")

    pyplot.xticks(rotation=45)

    pyplot.tight_layout()

    pyplot.savefig(
        "city_pm10_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()



# Function to create city-wise PM2.5 comparison chart
def plot_city_pm25(cleaned_data):

    pm25_data = cleaned_data[
        cleaned_data["pollutant_id"] == "PM2.5"
    ]

    city_pm25_mean = pm25_data.groupby(
        "city"
    )["pollutant_avg"].mean()

    pyplot.figure(figsize=(12, 6))

    pyplot.bar(
        city_pm25_mean.index,
        city_pm25_mean.values
    )

    pyplot.title("City-wise PM2.5 Average Concentration in Gujarat")
    pyplot.xlabel("City")
    pyplot.ylabel("PM2.5 Average Concentration")

    pyplot.xticks(rotation=45)

    pyplot.tight_layout()

    pyplot.savefig(
        "city_pm25_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()




# Function to compare PM10 and PM2.5 across cities
def plot_pm_comparison(cleaned_data):

    city_pm_comparison = cleaned_data[
        cleaned_data["pollutant_id"].isin(["PM10", "PM2.5"])
    ].pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    city_pm_comparison.plot(
        kind="bar",
        figsize=(12, 6)
    )

    pyplot.title("City-wise PM10 vs PM2.5 Comparison")
    pyplot.xlabel("City")
    pyplot.ylabel("Average Concentration")

    pyplot.xticks(rotation=45)
    pyplot.legend(title="Pollutant")

    pyplot.tight_layout()

    pyplot.savefig(
        "pm10_pm25_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()





# Function to create city-wise comparison of all pollutants
def plot_all_pollutants(cleaned_data):

    city_all_pollutant_mean = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    fig, axes = pyplot.subplots(4, 2, figsize=(18, 16))

    axes = axes.flatten()

    for i, pollutant in enumerate(city_all_pollutant_mean.columns):

        axes[i].bar(
            city_all_pollutant_mean.index,
            city_all_pollutant_mean[pollutant]
        )

        axes[i].set_title(f"{pollutant} Average Concentration by City")
        axes[i].set_xlabel("City")
        axes[i].set_ylabel("Average Concentration")
        axes[i].tick_params(axis="x", rotation=45)

    axes[7].set_visible(False)

    fig.suptitle(
        "City-wise Comparison of All Pollutants in Gujarat",
        fontsize=16
    )

    fig.text(
        0.5, 0.01,
        "Note: Missing bars indicate unavailable pollutant measurements, not zero concentration.",
        ha="center",
        fontsize=11
    )

    fig.tight_layout(rect=[0, 0.04, 1, 0.97])

    pyplot.savefig(
        "city_all_pollutants_comparison,2.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()



# Function to visualize top 3 cities for each pollutant
def plot_top_three_cities(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    fig, axes = pyplot.subplots(4, 2, figsize=(16, 16))
    axes = axes.flatten()

    for i, pollutant in enumerate(city_stats.columns):

        top_three = (
            city_stats[pollutant]
            .sort_values(ascending=False)
            .head(3)
        )

        axes[i].bar(
            top_three.index,
            top_three.values
        )

        axes[i].set_title(f"Top 3 Cities for {pollutant}")
        axes[i].set_xlabel("City")
        axes[i].set_ylabel("Average Concentration")

        axes[i].tick_params(axis="x", rotation=30)

    axes[7].set_visible(False)

    fig.suptitle(
        "Top 3 Cities by Pollutant in Gujarat",
        fontsize=16
    )

    fig.tight_layout(rect=[0, 0, 1, 0.97])

    pyplot.savefig(
        "top_three_cities_by_pollutant.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()




# Function to visualize bottom 3 cities for each pollutant
def plot_bottom_three_cities(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    fig, axes = pyplot.subplots(4, 2, figsize=(16, 16))
    axes = axes.flatten()

    for i, pollutant in enumerate(city_stats.columns):

        bottom_three = (
            city_stats[pollutant]
            .sort_values(ascending=True)
            .head(3)
        )

        axes[i].bar(
            bottom_three.index,
            bottom_three.values
        )

        axes[i].set_title(f"Bottom 3 Cities for {pollutant}")
        axes[i].set_xlabel("City")
        axes[i].set_ylabel("Average Concentration")

        axes[i].tick_params(axis="x", rotation=30)

    axes[7].set_visible(False)

    fig.suptitle(
        "Bottom 3 Cities by Pollutant in Gujarat",
        fontsize=16
    )

    fig.tight_layout(rect=[0, 0, 1, 0.97])

    pyplot.savefig(
        "bottom_three_cities_by_pollutant.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()




# Function to visualize pollutant concentration range
def plot_pollutant_range(cleaned_data):

    city_stats = cleaned_data.pivot_table(
        index="city",
        columns="pollutant_id",
        values="pollutant_avg",
        aggfunc="mean"
    )

    pollutant_range = (
        city_stats.max() - city_stats.min()
    ).sort_values(ascending=False)

    pyplot.figure(figsize=(10, 6))

    pyplot.bar(
        pollutant_range.index,
        pollutant_range.values
    )

    pyplot.title("Pollutant Concentration Range Across Gujarat Cities")
    pyplot.xlabel("Pollutant")
    pyplot.ylabel("Concentration Range")

    pyplot.tight_layout()

    pyplot.savefig(
        "pollutant_concentration_range.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()




# Function to visualize pollutant data availability
def plot_pollutant_availability(cleaned_data):

    pollutant_availability = cleaned_data.groupby(
        "pollutant_id"
    )["pollutant_avg"].agg(
        Total_Records="size",
        Available_Records="count"
    )

    pyplot.figure(figsize=(10, 6))

    pyplot.bar(
        pollutant_availability.index,
        pollutant_availability["Available_Records"]
    )

    pyplot.title("Data Availability by Pollutant")
    pyplot.xlabel("Pollutant")
    pyplot.ylabel("Number of Available Records")

    pyplot.tight_layout()

    pyplot.savefig(
        "pollutant_data_availability.png",
        dpi=300,
        bbox_inches="tight"
    )

    pyplot.close()