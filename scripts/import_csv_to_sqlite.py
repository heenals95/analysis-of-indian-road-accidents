from __future__ import annotations

import argparse
import csv
import sqlite3
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_CSV_PATH = ROOT_DIR / "datasets" / "indian_roads_dataset.csv"
DEFAULT_DB_PATH = ROOT_DIR / "db" / "roads.db"
DEFAULT_SCHEMA_PATH = ROOT_DIR / "sql" / "schema.sql"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Import the Indian roads CSV dataset into a SQLite database."
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=DEFAULT_CSV_PATH,
        help="Path to the source CSV file.",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="Path to the output SQLite database file.",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA_PATH,
        help="Path to the schema SQL file.",
    )
    return parser.parse_args()


def normalize_text(value: str) -> str | None:
    cleaned_value = value.strip()
    if not cleaned_value or cleaned_value.lower() == "none":
        return None
    return cleaned_value


def load_rows(csv_path: Path) -> list[tuple[object, ...]]:
    rows: list[tuple[object, ...]] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            rows.append(
                (
                    int(row["accident_id"]),
                    row["city"].strip(),
                    row["state"].strip(),
                    float(row["latitude"]),
                    float(row["longitude"]),
                    row["date"].strip(),
                    row["time"].strip(),
                    int(row["hour"]),
                    row["day_of_week"].strip(),
                    int(row["is_weekend"]),
                    row["road_type"].strip(),
                    int(row["lanes"]),
                    int(row["traffic_signal"]),
                    row["weather"].strip(),
                    row["visibility"].strip(),
                    int(row["temperature"]),
                    row["traffic_density"].strip(),
                    row["cause"].strip(),
                    row["accident_severity"].strip(),
                    int(row["vehicles_involved"]),
                    int(row["casualties"]),
                    int(row["is_peak_hour"]),
                    normalize_text(row["festival"]),
                    float(row["risk_score"]),
                )
            )
    return rows


def initialize_database(connection: sqlite3.Connection, schema_path: Path) -> None:
    schema_sql = schema_path.read_text(encoding="utf-8")
    connection.executescript(schema_sql)


def insert_rows(connection: sqlite3.Connection, rows: list[tuple[object, ...]]) -> None:
    connection.executemany(
        """
        INSERT INTO road_accidents (
            accident_id,
            city,
            state,
            latitude,
            longitude,
            accident_date,
            accident_time,
            hour,
            day_of_week,
            is_weekend,
            road_type,
            lanes,
            traffic_signal,
            weather,
            visibility,
            temperature,
            traffic_density,
            cause,
            accident_severity,
            vehicles_involved,
            casualties,
            is_peak_hour,
            festival,
            risk_score
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )


def main() -> None:
    args = parse_args()
    csv_path = args.csv.resolve()
    db_path = args.db.resolve()
    schema_path = args.schema.resolve()

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    db_path.parent.mkdir(parents=True, exist_ok=True)
    rows = load_rows(csv_path)

    with sqlite3.connect(db_path) as connection:
        initialize_database(connection, schema_path)
        insert_rows(connection, rows)
        total_rows = connection.execute(
            "SELECT COUNT(*) FROM road_accidents"
        ).fetchone()[0]

    print(f"Imported {total_rows} rows into {db_path}")


if __name__ == "__main__":
    main()