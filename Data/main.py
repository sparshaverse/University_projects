import pandas as pd

from analysis import (
    pollutant_statistics,
    city_pollutant_statistics,
    top_three_cities,
    bottom_three_cities,
    pollutant_concentration_range,
    pollutant_data_availability
)

from visualisation import (
    plot_pollutant_average,
    plot_city_pm10,
    plot_city_pm25,
    plot_pm_comparison,
    plot_all_pollutants,
    plot_top_three_cities,
    plot_bottom_three_cities,
    plot_pollutant_range,
    plot_pollutant_availability
)

#  Read CSV FILE
df = pd.read_csv("Data/air_quality.csv")


#  Filter Gujarat data
gujarat_df = df[
    df["state"] == "Gujarat"
].copy()

print("Gujarat data loaded successfully!")
print("Shape:",gujarat_df.shape)


# 1. Pollutant Statistics
result = pollutant_statistics(gujarat_df)
print("\n---------- Pollutant Statistics ----------")
print(result)


# 2. City-wise Pollutant Averages
city_result = city_pollutant_statistics(gujarat_df)
print("\n---------- City-wise Pollutant Averages ----------")
print(city_result)


# 3. Top 3 Cities
top_result = top_three_cities(gujarat_df)

for pollutant, cities in top_result.items():
    print(f"\n---------- Top 3 Cities for {pollutant} ----------")
    print(cities)


# 4. Bottom 3 Cities
bottom_result = bottom_three_cities(gujarat_df)

for pollutant, cities in bottom_result.items():
    print(f"\n---------- Bottom 3 Cities for {pollutant} ----------")
    print(cities)


# 5. Pollutant Concentration Range
range_result = pollutant_concentration_range(gujarat_df)
print("\n---------- Pollutant Concentration Range ----------")
print(range_result)


# 6. Pollutant Data Availability
availability_result = pollutant_data_availability(gujarat_df)
print("\n---------- Pollutant Data Availability ----------")
print(availability_result)


# Create pollutant average chart
plot_pollutant_average(gujarat_df)

print("\nPollutant average chart created successfully!")


# Create city-wise PM10 chart
plot_city_pm10(gujarat_df)

print("City-wise PM10 chart created successfully!")


# Create city-wise PM2.5 chart
plot_city_pm25(gujarat_df)

print("City-wise PM2.5 chart created successfully!")



# Create PM10 vs PM2.5 comparison chart
plot_pm_comparison(gujarat_df)

print("PM10 vs PM2.5 comparison chart created successfully!")


# Create all-pollutant comparison chart
plot_all_pollutants(gujarat_df)

print("All-pollutant comparison chart created successfully!")



# Create top 3 cities chart
plot_top_three_cities(gujarat_df)

print("Top 3 cities chart created successfully!")


# Create bottom 3 cities chart
plot_bottom_three_cities(gujarat_df)

print("Bottom 3 cities chart created successfully!")


# Create pollutant concentration range chart
plot_pollutant_range(gujarat_df)

print("Pollutant concentration range chart created successfully!")


# Create data availability visualization
plot_pollutant_availability(gujarat_df)
print("Data Availability chart created successfully!")



print("\nData Science module executed successfully!")