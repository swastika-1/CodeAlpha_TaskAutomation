"""
TASK 2: Extract all email addresses from a .txt file and save them to another file.
Concepts Used: re (regex), file handling, os
"""

import os
import re
from collections import Counter


# RFC-5321-inspired pattern – handles most real-world email addresses
EMAIL_PATTERN = re.compile(
    r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
)


def extract_emails(input_path: str) -> dict:
    """
    Read a text file and extract every email address found.

    Args:
        input_path: Path to the .txt file to scan.

    Returns:
        A dict with keys:
          'emails'     – list of all matched emails (with duplicates)
          'unique'     – sorted list of unique emails
          'duplicates' – dict of {email: count} for emails seen more than once
          'log'        – list of human-readable log lines
    """
    result = {
        "emails":     [],
        "unique":     [],
        "duplicates": {},
        "log":        [],
    }

    if not os.path.exists(input_path):
        result["log"].append(f"[ERROR] File not found: {input_path}")
        return result

    result["log"].append(f"[INFO]  Reading file: {input_path}")

    with open(input_path, "r", encoding="utf-8", errors="replace") as fh:
        lines = fh.readlines()

    result["log"].append(f"[INFO]  Total lines scanned: {len(lines)}")

    # ── Scan line by line so we can report which line each email came from ────
    all_found = []
    for line_no, line in enumerate(lines, start=1):
        matches = EMAIL_PATTERN.findall(line)
        for email in matches:
            all_found.append(email.lower())
            result["log"].append(
                f"[FOUND] Line {line_no:>3}: {email.lower()}"
            )

    result["emails"] = all_found

    # ── Unique & duplicate analysis ───────────────────────────────────────────
    counts = Counter(all_found)
    result["unique"]     = sorted(counts.keys())
    result["duplicates"] = {e: c for e, c in counts.items() if c > 1}

    result["log"].append("─" * 50)
    result["log"].append(
        f"[DONE]  Total found: {len(all_found)}  |  "
        f"Unique: {len(result['unique'])}  |  "
        f"Duplicates: {len(result['duplicates'])}"
    )

    return result


def save_emails(unique_emails: list, output_path: str, extra_info: dict) -> None:
    """
    Write extracted emails to a file with a tidy header.

    Args:
        unique_emails: Sorted list of unique email addresses.
        output_path:   Where to write the output .txt file.
        extra_info:    Dict containing 'total' and 'duplicates' keys.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write("=" * 50 + "\n")
        fh.write("  EXTRACTED EMAIL ADDRESSES\n")
        fh.write("=" * 50 + "\n")
        fh.write(f"  Total matches : {extra_info.get('total', '?')}\n")
        fh.write(f"  Unique        : {len(unique_emails)}\n")
        fh.write(f"  Duplicates    : {len(extra_info.get('duplicates', {}))}\n")
        fh.write("=" * 50 + "\n\n")

        fh.write("UNIQUE EMAIL ADDRESSES\n")
        fh.write("-" * 30 + "\n")
        for email in unique_emails:
            fh.write(email + "\n")

        if extra_info.get("duplicates"):
            fh.write("\nDUPLICATE EMAILS (email → count)\n")
            fh.write("-" * 30 + "\n")
            for email, count in sorted(extra_info["duplicates"].items()):
                fh.write(f"{email}  →  {count}x\n")

    print(f"Emails saved → {output_path}")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    BASE = os.path.dirname(os.path.abspath(__file__))

    INPUT_FILE  = os.path.join(BASE, "..", "sample_data", "emails_input", "contacts.txt")
    OUTPUT_FILE = os.path.join(BASE, "..", "outputs", "extracted_emails.txt")
    LOG_FILE    = os.path.join(BASE, "..", "outputs", "task2_log.txt")

    print("=" * 55)
    print("  TASK 2 – Extract Email Addresses")
    print("=" * 55)
    print(f"  Input  : {INPUT_FILE}")
    print(f"  Output : {OUTPUT_FILE}")
    print()

    result = extract_emails(INPUT_FILE)

    for line in result["log"]:
        print(line)

    if result["unique"]:
        save_emails(
            result["unique"],
            OUTPUT_FILE,
            {"total": len(result["emails"]), "duplicates": result["duplicates"]},
        )

    # Save log
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    with open(LOG_FILE, "w") as lf:
        lf.write("\n".join(result["log"]) + "\n")
    print(f"Log saved  → {LOG_FILE}")
