
from pathlib import Path
from collections import Counter
import hashlib
import csv

import openpyxl
import xlrd

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs" / "audit"
OUTPUT.mkdir(parents=True, exist_ok=True)

EXTENSIONS = {".xlsx", ".xls", ".xlsm", ".csv", ".pdf"}
EXCLUDED = {".venv", ".git", "outputs", "__pycache__"}

inventory = []
sheets = []
errors = []
hashes = {}


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def save_csv(filename, rows, columns):
    with (OUTPUT / filename).open(
        "w", newline="", encoding="utf-8-sig"
    ) as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


for path in sorted(ROOT.rglob("*")):
    if not path.is_file():
        continue

    relative = path.relative_to(ROOT)

    if any(part in EXCLUDED for part in relative.parts):
        continue

    if path.name.startswith("~$"):
        continue

    if path.suffix.lower() not in EXTENSIONS:
        continue

    record = {
        "folder": str(relative.parent),
        "filename": path.name,
        "extension": path.suffix.lower(),
        "size_bytes": path.stat().st_size,
        "sha256": "",
        "status": "OK",
    }

    try:
        file_hash = sha256_file(path)
        record["sha256"] = file_hash
        hashes.setdefault(file_hash, []).append(str(relative))

        if path.suffix.lower() in {".xlsx", ".xlsm"}:
            wb = openpyxl.load_workbook(
                path, read_only=True, data_only=True
            )
            try:
                for ws in wb.worksheets:
                    sheets.append({
                        "file": str(relative),
                        "sheet": ws.title,
                        "rows": ws.max_row,
                        "columns": ws.max_column,
                    })
            finally:
                wb.close()

        elif path.suffix.lower() == ".xls":
            wb = xlrd.open_workbook(str(path), on_demand=True)
            try:
                for ws in wb.sheets():
                    sheets.append({
                        "file": str(relative),
                        "sheet": ws.name,
                        "rows": ws.nrows,
                        "columns": ws.ncols,
                    })
            finally:
                wb.release_resources()

    except Exception as exc:
        record["status"] = "ERROR"
        errors.append({
            "file": str(relative),
            "error": str(exc),
        })

    inventory.append(record)

duplicates = [
    {"sha256": digest, "file": filename}
    for digest, files in hashes.items()
    if len(files) > 1
    for filename in files
]

save_csv(
    "file_inventory.csv",
    inventory,
    ["folder", "filename", "extension",
     "size_bytes", "sha256", "status"],
)

save_csv(
    "excel_sheets.csv",
    sheets,
    ["file", "sheet", "rows", "columns"],
)

save_csv(
    "duplicate_files.csv",
    duplicates,
    ["sha256", "file"],
)

save_csv(
    "audit_errors.csv",
    errors,
    ["file", "error"],
)

print("\nINDIA DIGITAL PAYMENTS — DATASET AUDIT")
print("-" * 45)
print("Total source files:", len(inventory))

for ext, count in sorted(
    Counter(r["extension"] for r in inventory).items()
):
    print(f"{ext}: {count}")

print("Excel sheets:", len(sheets))
print("Duplicate hash groups:",
      sum(len(v) > 1 for v in hashes.values()))
print("Audit errors:", len(errors))
print("\nReports saved in:", OUTPUT)
