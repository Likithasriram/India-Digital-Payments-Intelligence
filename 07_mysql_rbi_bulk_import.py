
import csv
import getpass
from pathlib import Path

import mysql.connector

# Project paths
ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "outputs" / "clean" / "rbi_payment_indicators_long.csv"

DB_NAME = "india_digital_payments_db"
TABLE_NAME = "rbi_payment_indicators_raw"
BATCH_SIZE = 500

# Source coordinates distinguish repeated observations across releases.
KEY_COLUMNS = ("observation_key",)

def main():
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    password = getpass.getpass("Enter MySQL root password: ")

    conn = mysql.connector.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password=password,
        database=DB_NAME,
    )
    cursor = conn.cursor()

    try:
        cursor.execute(f"SHOW COLUMNS FROM `{TABLE_NAME}`")
        table_columns = [
            row[0] for row in cursor.fetchall()
            if row[0] != "raw_id"
        ]

        with CSV_PATH.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            csv_columns = reader.fieldnames or []

            missing = set(csv_columns) - set(table_columns)
            if missing:
                raise ValueError(
                    f"CSV columns missing from MySQL table: {sorted(missing)}"
                )

            columns = [c for c in csv_columns if c != "raw_id"]

            # Load existing source-coordinate keys.
            key_sql = ", ".join(f"`{c}`" for c in KEY_COLUMNS)
            cursor.execute(f"SELECT {key_sql} FROM `{TABLE_NAME}`")

            existing = {
                tuple("" if x is None else str(x) for x in row)
                for row in cursor.fetchall()
            }

            print(f"Existing records: {len(existing)}")

            placeholders = ", ".join(["%s"] * len(columns))
            column_sql = ", ".join(f"`{c}`" for c in columns)

            insert_sql = (
                f"INSERT INTO `{TABLE_NAME}` ({column_sql}) "
                f"VALUES ({placeholders})"
            )

            batch = []
            inserted = 0
            skipped = 0

            for row in reader:
                key = tuple(row.get(c, "") for c in KEY_COLUMNS)

                if key in existing:
                    skipped += 1
                    continue

                existing.add(key)
                batch.append(tuple(row[c] or None for c in columns))

                if len(batch) >= BATCH_SIZE:
                    cursor.executemany(insert_sql, batch)
                    conn.commit()
                    inserted += len(batch)
                    print(f"Inserted {inserted} records...")
                    batch.clear()

            if batch:
                cursor.executemany(insert_sql, batch)
                conn.commit()
                inserted += len(batch)

            print("\nImport finished!")
            print(f"New records inserted: {inserted}")
            print(f"Existing/duplicate rows skipped: {skipped}")

            cursor.execute(f"SELECT COUNT(*) FROM `{TABLE_NAME}`")
            print(f"Total MySQL records: {cursor.fetchone()[0]}")

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    main()
