
from pathlib import Path
import csv
import openpyxl

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs" / "audit"
OUTPUT.mkdir(parents=True, exist_ok=True)

records = []

folders = [
    "RBI_Payment_Indicators",
    "NPCI_UPI_Historical",
    "NPCI_UPI_Operations_2026",
    "NPCI_IMPS",
    "NPCI_NETC",
]

for folder_name in folders:
    folder = ROOT / folder_name

    for file in sorted(folder.glob("*.xlsx")):
        try:
            wb = openpyxl.load_workbook(
                file, read_only=True, data_only=True
            )

            try:
                for ws in wb.worksheets:
                    for row_number, row in enumerate(
                        ws.iter_rows(
                            min_row=1,
                            max_row=min(12, ws.max_row),
                            values_only=True
                        ),
                        start=1
                    ):
                        values = [
                            str(value)[:200] if value is not None else ""
                            for value in row
                        ]

                        records.append({
                            "folder": folder_name,
                            "file": file.name,
                            "sheet": ws.title,
                            "row_number": row_number,
                            "non_empty_cells": sum(bool(v) for v in values),
                            "sample_values": " | ".join(values[:15])
                        })
            finally:
                wb.close()

        except Exception as exc:
            print(f"Error inspecting {file.name}: {exc}")

report = OUTPUT / "excel_structure_samples.csv"

with report.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "folder", "file", "sheet",
            "row_number", "non_empty_cells", "sample_values"
        ]
    )
    writer.writeheader()
    writer.writerows(records)

print("EXCEL STRUCTURE AUDIT COMPLETE")
print("Sampled rows:", len(records))
print("Report saved:", report)
