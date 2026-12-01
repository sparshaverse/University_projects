import pandas as pd
import sqlite3
import os

# Read CSV File
df = pd.read_csv("air_quality.csv.csv")

print("-----------------------------------")
print("                Head               ")
print("-----------------------------------")
print(df.head())

print("-----------------------------------")
print("                Tail               ")
print("-----------------------------------")
print(df.tail())

print("-----------------------------------")
print("                Shape              ")
print("-----------------------------------")
print(df.shape)

print("-----------------------------------")
print("               Columns             ")
print("-----------------------------------")
print(df.columns)

print("-----------------------------------")
print("                Info               ")
print("-----------------------------------")
df.info()

# Cities and States
print("-----------------------------------")
print("                Cities             ")
print("-----------------------------------")

print("Cities:")
print(df["city"].unique())

print("Monitoring Stations:")
print(df["station"].unique())

print("Column Names:")
print(df.columns.tolist())

print("Available States:")
print(df["state"].unique())

# Check State
state_name = "Gujarat"

if state_name in df["state"].values:
    print("Yes,it is present in the list")
else:
    print("No, it is not present in the list")

# Filter Gujarat Data
gujrat_data = df[df["state"] == "Gujarat"].copy()

print(gujrat_data.head())

print("Total Gujarat Records:", len(gujrat_data))

print("-------------------------------")
print("Cities in Gujarat")
print("-------------------------------")
print(gujrat_data["city"].unique())

print("-------------------------------")
print("Stations in Gujarat")
print("-------------------------------")
print(gujrat_data["station"].unique())

print("-------------------------------")
print("Total Stations in Gujarat")
print("-------------------------------")
print(gujrat_data["station"].nunique())

# Pollutant Information
print("Pollutant ID of Gujarat:")
print(gujrat_data["pollutant_id"].unique())

print("Last Update:")
print(gujrat_data["last_update"].unique())

print("First 10 Updates:")
print(gujrat_data["last_update"].head(10))

# Convert Last Update into DateTime
gujrat_data["last_update"] = pd.to_datetime(
    gujrat_data["last_update"],
    errors="coerce",
    dayfirst=True
)

print("Latest Update:")
print(gujrat_data["last_update"].max())

# Null Values
print("------------------------")
print("Null Values")
print("------------------------")

print(gujrat_data.isnull().sum())

# Duplicate Values
print("Duplicated Values:")
print(gujrat_data.duplicated().sum())

# Gujarat Cities and Stations
print("------------------------")
print("Gujarat Cities Stations")
print("------------------------")

print(gujrat_data.groupby("city")["station"].unique())

# Dataset Exploration Summary
print("-------------Dataset Exploration Summary---------------")

print("Total Gujarat Records:", len(gujrat_data))
print("Total Cities:", gujrat_data["city"].nunique())
print("Total Monitoring Stations:", gujrat_data["station"].nunique())
print("Total Pollutant Types:", gujrat_data["pollutant_id"].nunique())
print("Total Duplicated Records:", gujrat_data.duplicated().sum())

# Check Missing Values Together
print("------------------------")
print("Checking Missing Values")
print("------------------------")

pollutant_columns = [
    "pollutant_min",
    "pollutant_max",
    "pollutant_avg"
]

missing_together = gujrat_data[
    gujrat_data[pollutant_columns].isnull().all(axis=1)
]

print("Rows where all three values are missing:")
print(missing_together)

print("Shape of missing values:")
print(missing_together.shape)

#Check partial missing values
print(
    gujrat_data[pollutant_columns]
    .isnull()
    .sum(axis = 1)
    .value_counts()
    .sort_index()
    )



#Investigate duplicate measurement
duplicate_measurements = gujrat_data[
    gujrat_data.duplicated(
    subset = ["station", "pollutant_id", "last_update"],
    keep = False
    )
]
print("Duplicate measurement records :", duplicate_measurements)



# 4.1 Check negative Pollutant values

pollutant_columns = [
    "pollutant_min",
    "pollutant_max",
    "pollutant_avg"
]

for col in pollutant_columns:
    print(f"\nNegative values in {col}:")
    print(gujrat_data[gujrat_data[col] < 0][
        ["city", "station","pollutant_id", col]
        ])

#4.2 Check minimum greater than Maximum

invalid_range = gujrat_data[
    gujrat_data["pollutant_min"] >
    gujrat_data["pollutant_max"]
]

print(invalid_range)
print("Total invalid records:", len(invalid_range))


#Valid Records

valid_records = gujrat_data.dropna(
    subset=["pollutant_min", "pollutant_max", "pollutant_avg"]
)

invalid_avg = valid_records[
    (valid_records["pollutant_avg"] < valid_records["pollutant_min"]) |
    (valid_records["pollutant_avg"] > valid_records["pollutant_max"])
]

print("Invalid average records:")
print(invalid_avg)

print("Total invalid average records:", len(invalid_avg))


#4.3 Check average outside the minimum_maximum range
print("------------------------------------")
print("     Duplicate measurements         ")
print("------------------------------------")

invalid_avg = gujrat_data[
    (gujrat_data["pollutant_avg"] < gujrat_data["pollutant_min"]) | (gujrat_data["pollutant_avg"] > gujrat_data["pollutant_max"])
    ]
print(invalid_avg)
print("Total invalid average records:", len(invalid_avg))


#4.4 Check numeric data types

print(gujrat_data[pollutant_columns].dtypes)




print("-----------------------------------------------------------------------------------------------------")
print("                                             Cleaned Data Sets                                        ")
print("-----------------------------------------------------------------------------------------------------")

# 5.1 Creating a working copy

cleaned_data = gujrat_data.copy()

#5.2  Handle missing values

print("Missing Values before handling:")
print(cleaned_data.isnull().sum())

pollutant_columns = [
    "pollutant_min",
    "pollutant_max",
    "pollutant_avg"
    ]
missing_pollutant = cleaned_data[pollutant_columns].isnull().sum()

print("\nMissing pollutant readings:")
print(missing_pollutant)

print("\nTotal rows with all three polltant values missing:")

all_missing = cleaned_data[
    cleaned_data[pollutant_columns].isnull().all(axis=1)
]

#5.3 Handle Duplicate records

print("Before:",cleaned_data.duplicated().sum())

cleaned_data = cleaned_data.drop_duplicates()


#5.4 Handle invalid readings

invalid_data = cleaned_data[
    (cleaned_data[pollutant_columns] < 0).any(axis = 1)|
    (cleaned_data["pollutant_min"] > cleaned_data["pollutant_max"])|
    (cleaned_data["pollutant_avg"] < cleaned_data["pollutant_min"])|
    (cleaned_data["pollutant_avg"] > cleaned_data["pollutant_max"])
].copy()

print("Inavlid records found: ")
print(invalid_data)

print("Total invalid records : ", len(invalid_data))

cleaned_data = cleaned_data.drop(index = invalid_data.index)



#5.5 Verify the cleaned dataset

print("original Gujrat shape:", gujrat_data.shape)
print("cleaned dataset shape:", cleaned_data.shape)

print("Missing values:")
print(cleaned_data.isnull().sum())

print("Duplicate values: ")
print(cleaned_data.duplicated().sum())

print("\nFinal Data Cleaning Report")
print("Total Records :",len(cleaned_data))

print("\nMissing Values :")
print(cleaned_data.isnull().sum())

print("\nExact Duplicate Rows :",)
print(cleaned_data.duplicated().sum())

print("\nRows with all three pollutant values issing :")
print(cleaned_data[pollutant_columns].isnull().all(axis = 1).sum())

#5.6 Save the cleaned dataset
cleaned_data.to_csv(
    "gujrat_air_quality_cleaned.csv",
    index = False
)

check_data = pd.read_csv("gujrat_air_quality_cleaned.csv")

print("Saved file preview:", check_data.shape)
print("Saved file preview:")
print(check_data.head())


print("--------------------------------------------------------")
print("             Creating a folder for Database             ")
print("--------------------------------------------------------")


os.makedirs("database", exist_ok = True)
print("Database Folder created Successfully!.🎉🎉🎉🎉🎉🎉🎉🎉🎉🎉")


#cleaned csv file
print("------------------------------------------------")
print("                 Clean Data Set                 ")
print("------------------------------------------------")
cleaned_data = pd.read_csv("gujrat_air_quality_cleaned.csv")
print("Cleaned dataset leaded successfully!🥂🥂🥂🥂")

print("-------------------------------------------")
print("            Shape of the data set          ")
print("-------------------------------------------")
print("Dataset Shape:")
print(cleaned_data.shape)

print("---------------------------------------------------")
print("            1st 5 records of the data set          ")
print("---------------------------------------------------")

print("First 5 Records:")
print(cleaned_data.head())


print("---------------------------------------------")
print("            Creating SQLITE Database         ")
print("---------------------------------------------")

conn = sqlite3.connect("database/air_quality.db")
print("SQLite database connected Successfully!🥳🥳🥳🥳🥳")

print("----------------------------------------------------")
print("            Storing data in SQLITE Database         ")
print("----------------------------------------------------")

cleaned_data.to_sql(
    "air_quality",
    conn,
    if_exists = "replace",
    index = False
)

print("Data succesfully stored in the SQLite Database!🎊🎊🎊🎊🎊🎊")


tables = pd.read_sql_query(
    "Select name From sqlite_master Where type = 'table';",
    conn
)

print("Table in databse: ")
print(tables)


print("---------------------------------------------------")
print("            1st 5 records of the database          ")
print("---------------------------------------------------")


result = pd.read_sql_query(
    "Select * From air_quality LIMIT 5;",
    conn
)

print("First 5 records from Database : ")
print(result)


print("-------------------------------------------------")
print("   -------------------------------------------   ")
print("                   Total records                 ")
print("   -------------------------------------------   ")
print("-------------------------------------------------")



count = pd.read_sql_query(
    "Select COUNT(*) AS total_records From air_quality;",
    conn
)

print("Total records stored in database:")
print(count)


print("---------------------------------------------------")
print("              Retrieving Gujrat Cities             ")
print("---------------------------------------------------")

cities = pd.read_sql_query(
    "Select DISTINCT city From air_quality;",
    conn
)

print("Cities avalilabe in databse:")
print(cities)


print("---------------------------------------------------")
print("              Average Pollutant Values             ")
print("---------------------------------------------------")

city_average = pd.read_sql_query(
    """
Select city,
    pollutant_id,
    Avg(pollutant_avg) AS average_pollution
From air_quality
Group BY city, pollutant_id;
    """,
    conn
)

print("Average pollutant values by city:")
print(city_average)


print("------------------------------------------------------------")
print("             5 Highest Average Pollutant Values             ")
print("------------------------------------------------------------")

highest_pollutant = pd.read_sql_query(
    """
Select city,
    pollutant_id,
    pollutant_avg
From air_quality
Where pollutant_avg IS NOT NULL
ORDER BY pollutant_avg DESC
LIMIT 5;
    """,
    conn
)

print("Top 5 highest pollutant readings:")
print(highest_pollutant)

print("-----------------------------------------------------")
print("             Closing Database Connection             ")
print("-----------------------------------------------------")


conn.close()

print("Database Connection closed Successsfully!🔒🔒🔒🔒🔒")
