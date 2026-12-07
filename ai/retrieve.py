"""Search the prepared knowledge base with a temporary SQLite FTS5 index."""

import argparse
import json
from pathlib import Path
import re
import sqlite3
import sys
import unicodedata

KNOWLEDGE_BASE = Path(__file__).resolve().parents[1] / "outputs/ai/knowledge_base.jsonl"
LIMIT = 3

ALIASES = {
    "upi": ("unified payments interface", "unified payment interface"),
    "imps": ("immediate payment service",),
    "netc": ("national electronic toll collection", "fastag", "fas tag"),
    "rbi": ("reserve bank of india", "reserve bank"),
    "npci": ("national payments corporation of india",),
    "rtgs": ("real time gross settlement",),
    "neft": ("national electronic funds transfer",),
}

STOP_WORDS = frozenset("""
a an and are as at be by can could did do does for from how i in is it me
of on or please show tell the to was were what when where which who will
with would about explain describe
""".split())

RELATED_TERMS = {"methodology": ("model suitability", "diagnostics")}


def normalize_query(query):
    """Build a safe FTS expression requiring every meaningful query concept."""
    normalized = unicodedata.normalize("NFKC", query).casefold()
    words = " ".join(re.findall(r"[^\W_]+", normalized))
    for acronym, variants in ALIASES.items():
        for variant in variants:
            words = re.sub(rf"\b{variant}\b", acronym, words)
    terms = dict.fromkeys(word for word in words.split() if word not in STOP_WORDS)
    expressions = []
    for term in terms:
        variants = (*ALIASES.get(term, ()), *RELATED_TERMS.get(term, ()))
        choices = " OR ".join(f'"{value}"' for value in (term, *variants))
        expressions.append(f"({choices})")
    return " AND ".join(expressions)


class Retriever:
    """Keep an index and its source records in memory for the session."""

    def __init__(self, path=KNOWLEDGE_BASE, *, include=None):
        self.connection = sqlite3.connect(":memory:")
        try:
            self.connection.execute("""
                CREATE VIRTUAL TABLE chunks USING fts5(
                    chunk_id UNINDEXED, section, title, text,
                    tokenize='porter unicode61'
                )
            """)
            with path.open(encoding="utf-8") as handle:
                self.records = {}
                for line in handle:
                    record = json.loads(line)
                    if include is not None and not include(record):
                        continue
                    chunk_id = record["chunk_id"]
                    if chunk_id in self.records:
                        raise ValueError(f"Duplicate chunk ID: {chunk_id}")
                    self.records[chunk_id] = record
            self.connection.executemany(
                "INSERT INTO chunks VALUES (?, ?, ?, ?)",
                ((key, row["section"], row.get("title", ""), row["text"])
                 for key, row in self.records.items()),
            )
        except Exception:
            self.connection.close()
            raise

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        self.connection.close()

    def search(self, query):
        """Return up to three matches with native BM25 scores, lower first."""
        expression = normalize_query(query)
        if not expression:
            return []
        matches = self.connection.execute("""
            SELECT chunk_id, bm25(chunks, 0.0, 2.0, 0.5, 1.0) AS score
            FROM chunks
            WHERE chunks MATCH ?
            ORDER BY score, chunk_id
            LIMIT ?
        """, (expression, LIMIT))
        return [{**self.records[chunk_id], "score": score} for chunk_id, score in matches]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find source excerpts in the local payments corpus.")
    parser.add_argument("query", help="Question or search keywords")
    args = parser.parse_args(argv)
    try:
        with Retriever() as retriever:
            results = retriever.search(args.query)
    except (OSError, ValueError, KeyError, sqlite3.Error) as error:
        parser.exit(2, f"Retrieval failed: {error}\n")

    if not results:
        print("No matching evidence in the knowledge base."
              if normalize_query(args.query) else "Enter a question or payment-related keywords.")
    for rank, result in enumerate(results, 1):
        reference = result["section"]
        if "page" in result:
            reference = (f"FY {result['reporting_year']}, PDF page {result['page']}, "
                         f"printed page {result['printed_page']}, {reference}")
        print(f"{rank}. {result['source_file']} | {reference} | "
              f"BM25 {result['score']:.6f} | {result['chunk_id']}")
        print(result["text"], end="\n\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
