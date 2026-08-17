#!/usr/bin/env python3

import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "tprm-wishlist.csv"
NORMALIZED_PATH = ROOT / "data" / "derived" / "tprm-normalized.csv"
SUMMARY_PATH = ROOT / "data" / "derived" / "tprm-summary.md"

FIELD_MAP = {
    "Venture": "venture",
    "Vendor": "vendor",
    "Requestor ": "requestor",
    "Assignment": "assignment",
    "Entered into Gateway?": "entered_gateway",
    "TPRM Engagement ID": "engagement_id",
    "CoRe Procurement Request (CPR) ": "cpr",
    "Function": "function",
    "Outcome": "outcome",
}


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")


def find_header_row(rows: list[list[str]]) -> int:
    for index, row in enumerate(rows):
        values = {cell.strip() for cell in row}
        if "Venture" in values and "Vendor" in values:
            return index
    raise ValueError("Could not find the CSV header row.")


def derive_status(row: dict[str, str]) -> str:
    outcome = row["outcome"].lower()
    entered_gateway = row["entered_gateway"].lower()

    if "approved" in outcome:
        return "done"
    if entered_gateway == "yes":
        return "submitted"
    if outcome:
        return "in progress"
    return "intake"


def build_labels(row: dict[str, str]) -> str:
    labels = ["type:vendor-request"]

    if row["venture"]:
        labels.append(f"venture:{slugify(row['venture'])}")
    if row["assignment"]:
        labels.append(f"owner:{slugify(row['assignment'])}")
    if row["function"]:
        labels.append(f"function:{slugify(row['function'])}")

    return ", ".join(labels)


def normalize() -> list[dict[str, str]]:
    with RAW_PATH.open(newline="", encoding="utf-8-sig") as handle:
        rows = [row for row in csv.reader(handle) if any(cell.strip() for cell in row)]

    header_index = find_header_row(rows)
    header = rows[header_index]
    raw_data = rows[header_index + 1 :]

    normalized_rows = []
    for source_row, row in enumerate(raw_data, start=header_index + 2):
        padded = row + [""] * (len(header) - len(row))
        record = dict(zip(header, padded))
        normalized = {target: record.get(source, "").strip() for source, target in FIELD_MAP.items()}
        normalized["source_row"] = str(source_row)
        normalized["workflow_status"] = derive_status(normalized)
        normalized["issue_title"] = f"{normalized['venture']} - {normalized['vendor']}".strip(" -")
        normalized["labels"] = build_labels(normalized)
        normalized_rows.append(normalized)

    return normalized_rows


def write_csv(rows: list[dict[str, str]]) -> None:
    fieldnames = [
        "source_row",
        "issue_title",
        "workflow_status",
        "venture",
        "vendor",
        "requestor",
        "assignment",
        "entered_gateway",
        "engagement_id",
        "cpr",
        "function",
        "outcome",
        "labels",
    ]

    with NORMALIZED_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_summary(rows: list[dict[str, str]]) -> None:
    ventures = Counter(row["venture"] for row in rows if row["venture"])
    assignments = Counter(row["assignment"] for row in rows if row["assignment"])
    requestors = Counter(row["requestor"] for row in rows if row["requestor"])
    statuses = Counter(row["workflow_status"] for row in rows if row["workflow_status"])

    lines = [
        "# TPRM Seed Summary",
        "",
        f"- Total rows: {len(rows)}",
        "",
        "## By Venture",
        "",
    ]

    lines.extend(f"- {name}: {count}" for name, count in ventures.most_common())
    lines.extend(["", "## By Assignment", ""])
    lines.extend(f"- {name}: {count}" for name, count in assignments.most_common())
    lines.extend(["", "## By Workflow Status", ""])
    lines.extend(f"- {name}: {count}" for name, count in statuses.most_common())
    lines.extend(["", "## Top Requestors", ""])
    lines.extend(f"- {name}: {count}" for name, count in requestors.most_common(10))

    SUMMARY_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    rows = normalize()
    write_csv(rows)
    write_summary(rows)
    print(f"Wrote {NORMALIZED_PATH}")
    print(f"Wrote {SUMMARY_PATH}")


if __name__ == "__main__":
    main()
