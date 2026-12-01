
import pandas as pd
import json
import os
import sqlite3


# ==================================================
# 1. PROJECT FILE PATHS
# ==================================================

folder = os.path.dirname(os.path.abspath(__file__))

csv_path = os.path.join(folder, "gujrat_air_quality_cleaned.csv")
json_path = os.path.join(folder, "air_quality.json")
analyzed_path = os.path.join(folder, "analyzed_air_quality.json")
database_path = os.path.join(folder, "database", "air_quality.db")


# ==================================================
# 2. LOAD DATA FROM SQLITE DATABASE
# ==================================================

def load_data_from_database():

    if not os.path.exists(database_path):
        raise FileNotFoundError("SQLite database not found.")

    conn = sqlite3.connect(database_path)

    try:
        data = pd.read_sql_query(
            "SELECT * FROM air_quality",
            conn
        )

        required_columns = [
            "city",
            "station",
            "pollutant_id",
            "pollutant_avg"
        ]

        missing_columns = [
            column for column in required_columns
            if column not in data.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Required database columns are missing: {missing_columns}"
            )

        data["pollutant_avg"] = pd.to_numeric(
            data["pollutant_avg"],
            errors="coerce"
        )

        return data

    finally:
        conn.close()


# ==================================================
# 3. EXISTING BACKEND PROCESSING
# ==================================================

def run_backend_checks():

    print("============================================================")
    print("1. CONVERT CLEANED GUJARAT CSV TO JSON")
    print("============================================================")

    if not os.path.exists(csv_path):
        raise FileNotFoundError(
            "Cleaned Gujarat CSV not found. Run air_exploration.py first."
        )

    df = pd.read_csv(csv_path)

    records = df.to_dict(orient="records")

    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, default=str)

    print("CSV converted to JSON successfully!")
    print("Total Gujarat records:", len(records))


    print("\n============================================================")
    print("2. READ AND ANALYZE JSON DATA")
    print("============================================================")

    with open(json_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    df = pd.DataFrame(data)

    print("\n--- First 5 Records ---")
    print(df.head())

    print("\n--- Dataset Shape ---")
    print(df.shape)

    print("\n--- Column Names ---")
    print(df.columns.tolist())

    print("\n--- Missing Values ---")
    print(df.isnull().sum())

    print("\n--- Dataset Information ---")
    df.info()

    print("\n--- Exact Duplicate Records ---")
    print(df.duplicated().sum())


    print("\n============================================================")
    print("3. POLLUTANT AVERAGE STATISTICS")
    print("============================================================")

    if "pollutant_avg" in df.columns:

        df["pollutant_avg"] = pd.to_numeric(
            df["pollutant_avg"],
            errors="coerce"
        )

        print(df["pollutant_avg"].describe())


    print("\n============================================================")
    print("4. SAVE ANALYSIS-READY JSON")
    print("============================================================")

    df.to_json(
        analyzed_path,
        orient="records",
        indent=4
    )

    print("Analysis-ready JSON saved successfully!")


    print("\n============================================================")
    print("5. CHECK SQLITE DATABASE")
    print("============================================================")

    if not os.path.exists(database_path):
        raise FileNotFoundError(
            "Database not found. Run air_exploration.py first."
        )

    conn = sqlite3.connect(database_path)

    try:
        print("SQLite database connected successfully!")

        count = pd.read_sql_query(
            "SELECT COUNT(*) AS total_records FROM air_quality",
            conn
        )

        print("\n--- Total Database Records ---")
        print(count)

        state_count = pd.read_sql_query(
            """
            SELECT state, COUNT(*) AS records
            FROM air_quality
            GROUP BY state
            ORDER BY records DESC
            """,
            conn
        )

        print("\n--- Records According to State ---")
        print(state_count)

        duplicates = pd.read_sql_query(
            """
            SELECT state, city, station, pollutant_id, last_update,
                   COUNT(*) AS record_count
            FROM air_quality
            GROUP BY state, city, station, pollutant_id, last_update
            HAVING COUNT(*) > 1
            """,
            conn
        )

        print("\n--- Repeated Measurements ---")
        print(duplicates)

    finally:
        conn.close()

    print("\nDatabase connection closed successfully!")
    print("Backend processing completed successfully!")


# ==================================================
# 6. RUN BACKEND ONLY WHEN EXECUTED DIRECTLY
# ==================================================

if __name__ == "__main__":
    run_backend_checks()
