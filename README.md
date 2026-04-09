# Indian Road Accident Analysis

This repository is a small data analysis project built around a realistic workflow: load a CSV dataset into SQLite, apply a normalized schema with validation rules, and answer analytical questions using SQL.

The project is intentionally simple to run locally, but still demonstrates practical data work: ingestion, schema design, indexing, and query-based analysis.

## Project Snapshot

- Dataset: 20,000 accident records from `datasets/indian_roads_dataset.csv`
- Coverage: 8 cities across 7 states
- Storage: SQLite database generated at `db/roads.db`
- Main focus: accident trends, severity patterns, road conditions, weather impact, and peak-hour risk

## What This Project Demonstrates

- Converting raw CSV data into a queryable relational database
- Designing a SQL schema with constraints for data quality
- Adding indexes to support common analytical queries
- Writing analysis queries that answer business-style and interview-style questions
- Keeping the workflow reproducible with a single import script

## Repository Structure

- `datasets/` contains the source CSV dataset
- `scripts/import_csv_to_sqlite.py` imports the dataset into SQLite
- `scripts/Road_accidents_project.ipynb` contains notebook-based exploration and SQL analysis
- `sql/schema.sql` defines the `road_accidents` table and indexes
- `sql/analysis_queries.sql` contains reusable analysis queries
- `db/` stores the generated SQLite database

## Data Model

The SQLite table captures accident location, time, road conditions, traffic conditions, severity, casualties, and a risk score.

Key fields include:

- Location: city, state, latitude, longitude
- Time: accident date, accident time, hour, day of week, weekend flag, peak-hour flag
- Road context: road type, lanes, traffic signal, traffic density
- Conditions: weather, visibility, temperature, festival
- Outcome: accident severity, vehicles involved, casualties, risk score

The schema also includes validation checks such as valid hour ranges, binary flags, positive lane counts, and bounded risk scores.

## How To Run

Use Python 3.10+.

```bash
python scripts/import_csv_to_sqlite.py
```

This command:

- reads `datasets/indian_roads_dataset.csv`
- applies the schema from `sql/schema.sql`
- creates or refreshes `db/roads.db`
- inserts all rows into the `road_accidents` table

The import script also supports optional arguments if you want to point to a different CSV, database file, or schema file:

```bash
python scripts/import_csv_to_sqlite.py --csv <path-to-csv> --db <path-to-db> --schema <path-to-schema>
```

## Analysis Questions Covered

The SQL in `sql/analysis_queries.sql` is built around questions such as:

- Which cities have the highest accident counts?
- How does accident severity vary by state?
- Which weather conditions have the highest average risk score?
- What share of accidents happen during peak hours in each city?
- How do monthly accident counts and casualties change over time?
- How does road type relate to severity and number of vehicles involved?

## Example Query

```sql
SELECT city,
	   SUM(CASE WHEN is_peak_hour = 1 THEN 1 ELSE 0 END) AS peak_hour_accidents,
	   COUNT(*) AS total_accidents,
	   ROUND(100.0 * SUM(CASE WHEN is_peak_hour = 1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS peak_hour_pct
FROM road_accidents
GROUP BY city
HAVING COUNT(*) >= 5
ORDER BY peak_hour_pct DESC, total_accidents DESC;
```

## Tools Used

- Python for data ingestion
- SQLite for storage and querying
- SQL for schema design and analysis
- Jupyter Notebook for exploratory analysis

## Notes

- The database file in `db/` is a generated artifact and can be recreated from the CSV.
- This repository is focused on analysis and data modeling rather than building a web application or dashboard.

