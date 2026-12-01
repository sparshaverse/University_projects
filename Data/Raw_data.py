import pandas as pd        #importing pandas library
import numpy as np         #importing numpy library

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as pyplot            #importing matplotlib library

df = pd.read_csv("Data/air_quality.csv")
print("\n------------first five ROWS--------------")      #Display the first five records
print(df.head())
print("\n------------------shape------------------")      #Display the shape of the Dataset
print(df.shape)
print("\n-----------------columns-----------------")      #Display the all columns
print(df.columns)
print("\n------------------info-------------------")      #Display the info
df.info()
print("\n----------------describe-----------------")      #Display the describe of Dataset
print(df.describe())

print("\n--------------Overall Null Values--------------")        #Display the overall null values in the Dataset
print(df.isnull().sum())

print("\n----------------Overall Duplicated Values----------------")      #Display the overall Dupliate values
print(df.duplicated().sum())

print("\n-----------------All States------------------")          #Display the all states
print(df["state"].unique())              #states

print("\n--------------Counts the states---------------")
print(df["state"].value_counts())       #counts the records state-wise

#  Display the overall Null values in Pollutant min, max and avg

print("\n--------------------Overall null values in pollutant min,max & avg -------------------------")
print(df[["pollutant_min","pollutant_max","pollutant_avg"]].isnull().sum())

#  Display the percentage of each Pollutant column missing

print("\n---------------Overall percentage of the null values in pollutants-------------------")
print(df[["pollutant_min","pollutant_max","pollutant_avg"]].isnull().mean()*100)   


# Count records where all three pollutant measurements are missing

all_pollutants_missing = df[
    df[["pollutant_min", "pollutant_max", "pollutant_avg"]]
    .isnull().all(axis=1)
]

print("\n-------------- Records with All Three Pollutant Values Missing -------------")
print("Total records:", len(all_pollutants_missing))

#  Copying the Gujarat Data

gujarat_df = df[df["state"] == "Gujarat"].copy() 

print("\n------------ Gujarat Dataset Shape ------------")      #Display the Shape of Gujarat Dataset 
print(gujarat_df.shape)

print("\n--------------------Cities in Gujarat----------------------")
print(gujarat_df["city"].unique())                           #display the cities of gujarat state
print("Total cities:",gujarat_df["city"].nunique())

#  display all stations in gujarat

print("\n-----------------All station in Gujarat-------------------")
print(gujarat_df[["city","station"]].drop_duplicates().sort_values("city"))
print("Total Unique city-Stations Combination:",gujarat_df[["city","station"]].drop_duplicates().shape[0])

# Counts the stations in city-wise

print("\n--------------------City-wise Station Counts-------------------")
print(gujarat_df.groupby(['city'])["station"].nunique())

#  Display the all Pollutant Types

print("------------------pollutant Types---------------")
print(gujarat_df["pollutant_id"].unique())

#  Counts the pollutant records by pollutant id's

print("----------------pollutant Record Counts-----------------")
print(gujarat_df["pollutant_id"].value_counts())

# Display the Null values in Pollutant min, max and avg in Gujarat

print("\n--------------------Null Values in pollutant min,max & avg in Gujarat -------------------------")
print(gujarat_df[["pollutant_min","pollutant_max","pollutant_avg"]].isnull().sum())

#  Display the percentage of Null values in pollutants in Gujarat

print("\n---------------Percentage of the Null Values in pollutants in Gujarat-------------------")
print(gujarat_df[["pollutant_min","pollutant_max","pollutant_avg"]].isnull().mean()*100)   #percentage of each column missing

pollutant_columns = [
    "pollutant_min",
    "pollutant_max",
    "pollutant_avg"
]

all_missing = gujarat_df[
    gujarat_df[pollutant_columns].isnull().all(axis = 1)
]
#  Total missing Pollutants value records

print("\n--------------------All Three Pollutant values Missing--------------------")

print("Total missing Pollutant value records :",len(all_missing))


#3. Check duplicate measurements

duplicate_measurements = gujarat_df.duplicated(
    subset = ["city","station","pollutant_id","last_update"]
)
print("\n-----------------Duplicate Measurements--------------")
print("Duplicate measurements:",duplicate_measurements.sum())

#Gujarat Data Validation
# 4.1 Validate pollutant readings
#  Negative value check

negative_values = gujarat_df[pollutant_columns] < 0
print("\n-----------------Negative Pollutant Values----------------")
print("Negative Values :",negative_values.sum())

# 4.2 checking minimum greater than maximum

invalid_min = gujarat_df[
    gujarat_df["pollutant_min"] > gujarat_df["pollutant_max"]
]

print("\n***Records where pollutant Minimum is greater than Maximum***\n")
print(invalid_min)
print("Total Inavlid records:",len(invalid_min))

# 4.3 Check whether the average pollutant is in btw minimum and maximum

invalid_avg = gujarat_df[
    (gujarat_df["pollutant_avg"] < gujarat_df["pollutant_min"]) |
    (gujarat_df["pollutant_avg"] > gujarat_df["pollutant_max"])
]

print("\n***Records where average is ouside in the min-max range***\n")
print(invalid_avg)
print("\n---------------Total invalid avg pollutant records------------------")
print("Total invalid average records : ",len(invalid_avg))

# 5. Data Preparation and Final Validation
# 5.1 Create a separate copy

cleaned_data = gujarat_df.copy()

print("\n-------------------Original Dataset------------------")
print(gujarat_df.shape)

print("\n-------------------cleaning Dataset------------------")
print(cleaned_data.shape)

#partially miising pollutant records

partial_missing = cleaned_data[
    cleaned_data[pollutant_columns].isnull().any(axis=1) & 
    ~cleaned_data[pollutant_columns].isnull().all(axis=1)
]

print("\n----------------Partailly Mising Pollutant records----------------")
print(partial_missing)
print("Total Parial missing records :",len(partial_missing))

#missing values in all columns

print("\n------------ Missing Values in All Columns ------------")
print(cleaned_data.isnull().sum())

#  Missing Records in all Pollutant Columns

all_missing_records = cleaned_data[
    cleaned_data[pollutant_columns].isnull().all(axis=1)
]

print("\n------------ Records with All Pollutant Values Missing ------------")
print(all_missing_records)

#changing the datetime format into pandas datetime format

cleaned_data["last_update"] = pd.to_datetime(
    cleaned_data["last_update"],
    errors = "coerce"
)

print("\n---------------- Timestamp Data Type ----------------")
print(cleaned_data["last_update"].dtype)

print("\n--------------- Invalid or Missing Timestamps ---------------")
print(cleaned_data["last_update"].isnull().sum())

print("\n--------------- Oldest Reading --------------")
print(cleaned_data["last_update"].min())

print("\n--------------- Latest Reading ----------------")
print(cleaned_data["last_update"].max())

print("\n-------------- Unique Timestamps --------------")
print(cleaned_data["last_update"].nunique())

print("\n-------------- Timestamp Record Counts --------------")
print(cleaned_data["last_update"].value_counts())

print("\n------------ Zero Pollutant Values ------------")
print((cleaned_data[pollutant_columns] == 0).sum())

#  Identifying the zero Records

zero_records = cleaned_data[
    (cleaned_data[pollutant_columns] == 0).any(axis=1)
]

print(zero_records)

#Identify the zero-reading pollutant

print("\n------------------Zero Pollutant Records-----------------")
print(
    zero_records[
        ["city","station","pollutant_id",
        "pollutant_min","pollutant_max","pollutant_avg"
    ]
    ]
)

print("\n-----------------Final Dataset Shape---------------")       #Final Dataset Shape
print(cleaned_data.shape)

print("\n-----------------Final Missing Values---------------")      #Final Missing Values
print(cleaned_data.isnull().sum())

#  Statisticl Analysis(EDA)
# Calculate descriptive statistics separately for each pollutant


print("\n-----------------Descriptive statistics of pollutant average-----------------")
print(cleaned_data["pollutant_avg"].describe())


print("\n-------------Median of Pollutant Average-------------")         #Median of the Pollutant Avg
print(cleaned_data["pollutant_avg"].median())


#  Pollutant wise Statistical Analysis


pollutant_stats = cleaned_data.groupby("pollutant_id")["pollutant_avg"].describe()


print("\n-----------------Pollutant Avg-wise Statistics------------------")
print(pollutant_stats)

pollutant_mean = cleaned_data.groupby("pollutant_id")["pollutant_avg"].mean()


#  Mean of the each Pollutant avg column


print("\n--------------Average Concenteration of Each Pollutanat---------------")
print(pollutant_mean)


# Creating the Bar Graph for Pollutant-wise avgerage Concentration

pyplot.figure(figsize = (10,5))

pyplot.bar(
    pollutant_mean.index,
    pollutant_mean.values
)

pyplot.title("Average Concentration of Different Pollutant in Gujarat")
pyplot.xlabel("Pollutant")
pyplot.ylabel("Average Concentration")

pyplot.savefig(
    "pollutant_Average_chart.png",
    dpi = 300,
    bbox_inches = "tight"
)

pyplot.close()

# Calculate city-wise average concentration for each pollutant

city_pollutant_mean = cleaned_data.groupby(
    ["city","pollutant_id"]
)["pollutant_avg"].mean()

print("\n--------------City-wise Pollutant Average concentration----------------")
print(city_pollutant_mean)

#  Filter the Records containing only PW10 Readings

pm10_data = cleaned_data[
    cleaned_data["pollutant_id"] == "PM10"
]

#  Calculate City-wise average PM10 Concentration

city_pm10_mean = pm10_data.groupby("city")["pollutant_avg"].mean()

print("\n----------------City-wise Pollutant Average PM10 Concentration----------------")
print(city_pm10_mean)

# City-wise PM10 Comparsion chart

pyplot.figure(figsize = (12,6))

pyplot.bar(
    city_pm10_mean.index,
    city_pm10_mean.values
)

pyplot.title("City-wise Average PM10 Concentration in Gujarat")
pyplot.xlabel("City")
pyplot.ylabel("Average PM10 Comncentration")

pyplot.xticks(rotation=45)

pyplot.savefig(
    "City_PM10_Comparision.png",
    dpi = 300,
    bbox_inches = "tight"
)
pyplot.close()

#  Filter the records containing only PM2.5 readings

pm25_data = cleaned_data[
    cleaned_data["pollutant_id"] == "PM2.5"
]

# Calculate citu-wise average PM2.5 concentration

city_pm25_data = pm25_data.groupby(["city"])["pollutant_avg"].mean()

print("\n-----------------city-wise Pollutant Average PM2.5 concentration---------------------")
print(city_pm25_data)

#  City-wise PM2.5 comparision chart

pyplot.figure(figsize=(12,6))

pyplot.bar(
    city_pm25_data.index,
    city_pm25_data.values
)

pyplot.title("City-wise Average PM2.5 concentration in Gujarat")
pyplot.xlabel("city")
pyplot.ylabel("Average PM2.5 Concetration")

pyplot.xticks(rotation = 45)

pyplot.savefig(
    "city_PM25_comparision.png",
    dpi = 300,
    bbox_inches = "tight"
)

pyplot.close()

#  compare pm10 and pm2.5 avearge concentration city-wise

city_pm_comparision = cleaned_data[
    cleaned_data["pollutant_id"].isin(["PM10","PM2.5"])
].pivot_table(
    index="city",
    columns="pollutant_id",
    values="pollutant_avg",
    aggfunc="mean"
)

print("----------------------------------------------------------------")
print("            ** City-wise PM10 and PM2.5 Comparision **          ")
print("----------------------------------------------------------------")
print(city_pm_comparision)

#  pm10 and pm2.5 comparison chart
city_pm_comparision.plot(
    kind = "bar",
    figsize=(12,6)
)

pyplot.title("City-wise PM10 and PM2.5 Comparsom in Gujarat")
pyplot.xlabel("City")
pyplot.ylabel("Average Concentration")

pyplot.xticks(rotation=45)

pyplot.legend(title = "Pollutant")

pyplot.savefig(
    "city_pm10_pm25_comparision.png",
    dpi = 300,
    bbox_inches = "tight"
)

pyplot.close()

#City-wise average concentration of all pollutants 

city_all_pollutant_mean = cleaned_data.pivot_table(
    index = "city",
    columns = "pollutant_id",
    values = "pollutant_avg",
    aggfunc = "mean"
)

print("-------------------------------------------------------------------------")
print("             City-wise Average Concentration of All Pollutants           ")
print("-------------------------------------------------------------------------")
print(city_all_pollutant_mean)

#First five records in the comparison of all pollutants in city wise
print("\n-----------First five records in comparison of all pollutants----------------")
print(city_all_pollutant_mean.head())

print("\n-----------Shape of comparison of all pollutants by city-wise--------------")
print(city_all_pollutant_mean.shape)

#  City-wise comparison chart of all Pollutants

fig, axes = pyplot.subplots(4, 2, figsize = (18, 16))

#covert the 2D axes arry into  a 1D arry
axes = axes.flatten()

#create a separate chart for each pollutant
for i, pollutant in enumerate(city_all_pollutant_mean.columns):

    axes[i].bar(
        city_all_pollutant_mean.index,
        city_all_pollutant_mean[pollutant]
    )

    axes[i].set_title(f"{pollutant} Average Concentration by City")

    axes[i].set_xlabel("City")
    axes[i].set_ylabel("Average_concentration")

    axes[i].tick_params(axis="x",rotation = 45)

#  Hide the unused eighth chart space
axes[7].set_visible(False)

#  Add an overall heading
fig.suptitle(
    "City-wise Comparison of All Pollutants in Gujarat",
    fontsize = 16

)

#  Explaining the missing measurements
fig.text(
    0.5, 0.01,
    "Note: Missing bars indicate unavailable pollutant measurements, not zero concentration.",
    ha = "center",
    fontsize = 11
)

#Adjust the soacing btw charts
fig.tight_layout(rect = [0, 0.04, 1, 0.97])

#save the figure 
pyplot.savefig(
    "city_all_pollutant_comparison",
    dpi = 300,
    bbox_inches = "tight"
)

pyplot.close()


# Find the city with the highest average concentration of each pollutant

highest_city = city_all_pollutant_mean.idxmax().sort_values()

highest_value = city_all_pollutant_mean.max().sort_values()

print("\n-------------------------------------------------------------------")
print("                Highest Pollutant Concentration by City             ")
print("--------------------------------------------------------------------")

# Create a summary of highest pollutant concentrations

highest_summary = pd.DataFrame({
    "City": city_all_pollutant_mean.idxmax(),
    "Average Concentration": city_all_pollutant_mean.max()
})

# Sort from highest to lowest concentration

highest_summary = highest_summary.sort_values(
    by="Average Concentration",
    ascending=False
)

print(highest_summary)


# Find the city with the lowest average concentration of each pollutant

lowest_city = city_all_pollutant_mean.idxmin()

lowest_value = city_all_pollutant_mean.min()

# Create a summary DataFrame
lowest_summary = pd.DataFrame({
    "City": lowest_city,
    "Average Concentration": lowest_value
})

# Sort from lowest to highest concentration
lowest_summary = lowest_summary.sort_values(
    by="Average Concentration",
    ascending=True
)

print("\n------------ Lowest Pollutant Concentration by City ------------")
print(lowest_summary)


# Calculate the concentration range of each pollutant

pollutant_range = (
    city_all_pollutant_mean.max()
    - city_all_pollutant_mean.min()
)

# Sort from highest range to lowest range
pollutant_range = pollutant_range.sort_values(ascending=False)

print("\n------------ Pollutant Concentration Range Across Cities ------------")
print(pollutant_range)

#  Rank cities for each pollutant
#  Create the ranking table

#  Rank cities separately for each pollutant

city_pollutant_ranking = city_all_pollutant_mean.rank(
    ascending = False,
    method = "dense"
)

city_pollutant_ranking = city_pollutant_ranking.astype("Int64")


print("\n----------------City-wise Pollutant Ranking-----------------")
print(city_pollutant_ranking.to_string())

# Top 3 cities


for pollutant in city_all_pollutant_mean.columns:
    
    print(f"\n----------------Top 3 Cities for {pollutant}-----------------")

    top_3 = city_all_pollutant_mean[pollutant].sort_values(
        ascending = False
    ).head(3)

    print(top_3)


#  Bottom 3 cities

for pollutant in city_all_pollutant_mean.columns:
    print(f"\n---------------Bottom 3 Cities for {pollutant}--------------")

    bottom_3 = city_all_pollutant_mean[pollutant].sort_values(
        ascending = True,

    ).head(3)

    print(bottom_3)


top_3_counts = {}

for pollutant in city_all_pollutant_mean.columns:

    top_3 = city_all_pollutant_mean[pollutant].sort_values(
        ascending=False
    ).head(3)

    for city in top_3.index:

        if city in top_3_counts:
            top_3_counts[city] += 1
        else:
            top_3_counts[city] = 1

top_3_summary = pd.Series(top_3_counts, name="Top 3 Frequency")

top_3_summary = top_3_summary.sort_values(ascending=False)

print("\n---------- Cities Frequently Appearing in Top 3 ----------")
print(top_3_summary)


# Count available pollutant measurements city-wise
city_pollutant_count = cleaned_data.pivot_table(
    index="city",
    columns="pollutant_id",
    values="pollutant_avg",
    aggfunc="count",
    fill_value=0
)

print("\n---------- City-wise Pollutant Data Availability ----------")
print(city_pollutant_count.to_string())


# Calculate pollutant-wise data availability

pollutant_availability = cleaned_data.groupby(
    "pollutant_id"
)["pollutant_avg"].agg(
    Total_Records = "size",
    Available_Records = "count"
)


#  Calculate missing records

pollutant_availability["Missing_Records"] = (
    pollutant_availability["Total_Records"]
    - pollutant_availability["Available_Records"]
)

print("\n-----------------Pollutant-wise Data Avalability----------------")
print(pollutant_availability)


#  Calculate data availability percerntage

pollutant_availability["Availability_Percentage"] = (
    pollutant_availability["Available_Records"]
    / pollutant_availability["Total_Records"]
) * 100

print("\n---------- Pollutant Data Availability Percentage ----------")
print(pollutant_availability)