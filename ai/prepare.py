"""Prepare attributable project text and reviewed RBI narrative excerpts."""

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import re

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DOCS = (
    "README_DATA_COLLECTION.txt",
    "docs/powerbi/STEP19_UNIFIED_ANALYTICS_PROPOSAL.md",
    "docs/powerbi/step19_kpi_dictionary.csv",
    "outputs/audit/forecasting_readiness_audit.md",
)
TITLE = "Payment and Settlement Systems and Information Technology"
MAX_CHARS = 1600

# PDF page, numbered paragraph, and reviewed last words of that paragraph.
REPORTS = (
    ("09PAYMENT29052025564CFE8E29164796AC1B2016508B51A6.pdf",
     "2024-25", 164, 15, "1439", (
         (1, 1, "and RuPay cards."),
         (1, 2, "sector and strengthening cyber security."),
         (6, 16, "cash-based remittances."),
         (6, 17, "RTGS and NEFT."),
         (7, 22, "easily accessed and used by persons with disabilities."),
         (7, 23, "digital payments."),
         (7, 24, "payments through third-party UPI applications."),
         (7, 26, "reducing manual overheads."),
         (8, 28, "through UPI."),
         (8, 31, "UPI has been enabled since June 2024."),
         (13, 44, "is underway."),
         (13, 45, "departments."),
         (13, 46, "wide array of functions."),
         (13, 47, "Microsoft Office."),
     )),
    ("09PAYMENT290526C6588B796E664822A2BD0DEB6452CAD4.pdf",
     "2025-26", 127, 12, "1469", (
         (1, 1, "cards continued."),
         (1, 2, "performance and security."),
         (4, 11, "operational since August 2025."),
         (4, 12, "December 2028 (Box IX.1)."),
         (5, 14, "the acquiring bank."),
         (5, 15, "ambit."),
         (5, 16, "acquirers."),
         (5, 17, "hour of settlement."),
         (5, 18, "Board (PRB) from May 9, 2025."),
         (6, 20, "payment aggregators."),
         (9, 30, "mechanism."),
         (9, 31, "systems."),
         (9, 32, "to a few hours."),
         (9, 34, "standalone primary dealers (SPDs)."),
         (11, 39, "for all applications under development."),
         (11, 40, "system audit assessments."),
         (12, 44, "autonomy."),
         (12, 45, "onboarded to the system."),
     )),
)


def chunk_blocks(blocks):
    """Pack prose blocks without crossing a section or splitting a line."""
    chunk = ""
    for block in blocks:
        if len(block) > MAX_CHARS:
            raise ValueError("Project documentation block exceeds the chunk limit")
        if chunk and len(chunk) + len(block) + 2 > MAX_CHARS:
            yield chunk
            chunk = ""
        chunk = f"{chunk}\n\n{block}" if chunk else block
    if chunk:
        yield chunk


def project_sections(path):
    if path.suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                yield row["KPI"], "\n".join(f"{key}: {value}" for key, value in row.items())
        return

    text = path.read_text(encoding="utf-8-sig")
    if path.suffix == ".txt":
        title, body = text.split("\n", 1)
        for chunk in chunk_blocks(body.strip().split("\n\n")):
            yield title, chunk
        return

    sections = re.split(r"(?m)^#{1,6} (.+)\n", text)
    for heading, body in zip(sections[1::2], sections[2::2]):
        # Index the methodological prose only for the forecasting audit.
        exclude_tables = path.name == "forecasting_readiness_audit.md"
        blocks = re.split(r"\n\s*\n", body.strip())
        for block in blocks:
            if not block or (exclude_tables and block.lstrip().startswith("|")):
                continue
            if block.startswith("|"):
                lines = block.splitlines()
                header = "\n".join(lines[:2])
                for line in lines[2:]:
                    yield heading, header + "\n" + line
            else:
                yield heading, block


def pdf_sections(path, year, first_page, page_count, selections):
    reader = PdfReader(path)
    if len(reader.pages) != page_count:
        raise ValueError(f"Unexpected page count in {path.name}")
    pages = [page.extract_text() for page in reader.pages]
    if TITLE.upper() not in " ".join(pages[0].split()):
        raise ValueError(f"Chapter title could not be verified in {path.name}")
    if not any(f"ANNUAL REPORT {year}" in page for page in pages):
        raise ValueError(f"Reporting year could not be verified in {path.name}")

    for page, number, ending in selections:
        raw = pages[page - 1]
        printed_page = first_page + page - 1
        if str(printed_page) not in raw.splitlines()[:4]:
            raise ValueError(f"Printed page mismatch in {path.name}, PDF page {page}")
        match = re.search(rf"(?ms)^IX\.{number}\s+(.+?)(?=^IX\.\d+\s|\Z)", raw)
        if not match:
            raise ValueError(f"Missing paragraph IX.{number} in {path.name}")
        normalized = " ".join(match[1].split())
        body, separator, _ = normalized.partition(ending)
        if not separator:
            raise ValueError(f"Missing reviewed end of IX.{number} in {path.name}")
        text = f"IX.{number} {body}{separator}"
        if re.search(r"(?mi)\b(?:table|chart)\s+IX\.|\bSource:\s*RBI", text):
            raise ValueError(f"Table or chart marker inside reviewed excerpt IX.{number}")
        yield page, printed_page, f"IX.{number}", text


def record(path, section, text, **metadata):
    if not text.strip() or len(text) > MAX_CHARS:
        raise ValueError(f"Empty or oversized chunk in {path}, {section}")
    identity = json.dumps([path, section, metadata, text], sort_keys=True, ensure_ascii=False)
    return {
        "chunk_id": hashlib.sha256(identity.encode("utf-8")).hexdigest()[:24],
        "source_file": Path(path).name,
        "source_path": path,
        "section": section,
        **metadata,
        "text": text,
    }


def build():
    records = [
        record(path, section, text)
        for path in DOCS
        for section, text in project_sections(ROOT / path)
    ]
    for filename, year, first_page, page_count, _, selections in REPORTS:
        path = f"RBI_Annual_Reports/{filename}"
        for page, printed, section, text in pdf_sections(
            ROOT / path, year, first_page, page_count, selections
        ):
            records.append(record(
                path, section, text, title=TITLE, reporting_year=year,
                page=page, printed_page=printed,
            ))
    return records


def write_outputs():
    records = build()
    counts = Counter(row["source_path"] for row in records)
    output = ROOT / "outputs/ai"
    output.mkdir(parents=True, exist_ok=True)
    with (output / "knowledge_base.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
        for row in records:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    lines = [
        "# Step 10.2 knowledge-base audit", "",
        f"{len(counts)} sources, 4 project documents and 2 RBI chapter PDFs. "
        f"{len(records)} chunks.", "",
        "| Source | Chunks | Extraction |",
        "| --- | ---: | --- |",
    ]
    for path in DOCS:
        lines.append(f"| `{path}` | {counts[path]} | UTF-8 text or structured KPI rows |")
    for filename, year, first, pages, chapter_id, selections in REPORTS:
        path = f"RBI_Annual_Reports/{filename}"
        url = f"https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id={chapter_id}"
        selected_pages = len({page for page, _, _ in selections})
        lines.append(
            f"| `{filename}` | {counts[path]} | [FY {year}]({url}), "
            f"{selected_pages} of {pages} PDF pages represented, "
            f"printed pages {first}–{first + pages - 1} in the chapter |"
        )
    lines.extend([
        "", "## Extraction and limits", "",
        f"- Both local PDFs identify Chapter IX as **{TITLE}**. "
        "The running headers verify the fiscal years. The RBI chapter links corroborate both.",
        "- RBI excerpts use reviewed, complete numbered paragraphs contained on one PDF page. "
        "The builder checks each paragraph boundary and preserves PDF and printed page numbers. "
        "Whitespace is normalized and inline footnote markers may remain.",
        "- PDF tables, charts, captions, footnotes, and paragraphs crossing page boundaries "
        "are outside the excerpt selection. The forecasting audit contributes prose only. "
        "The KPI dictionary retains its original formulas and units.",
        "- Use the RBI excerpts as historical narrative. Numeric statements in the corpus "
        "retain their source context and have not been independently reconciled. "
        "Use validated data extracts for exact figures and cross-period comparisons.",
        "", "Rebuild from the project root with `.venv\\Scripts\\python.exe -B -m ai.prepare`.", "",
    ])
    (output / "knowledge_base_audit.md").write_text(
        "\n".join(lines), encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    write_outputs()
