import duckdb

con = duckdb.connect()

file_path = "data_raw/bikeshare_2025_01.csv"

# Preview first 5 rows
preview = con.execute(f"""
    SELECT *
    FROM read_csv_auto(
        '{file_path}',
        ignore_errors=true,
        sample_size=-1
    )
    LIMIT 5
""").fetchdf()

print("First 5 rows:")
print(preview)
print("\nColumns:")
print(preview.columns)

# Count rows
row_count = con.execute(f"""
    SELECT COUNT(*) AS total_rows
    FROM read_csv_auto(
        '{file_path}',
        ignore_errors=true,
        sample_size=-1
    )
""").fetchone()

print("\nTotal rows:", row_count[0])

con.close()
