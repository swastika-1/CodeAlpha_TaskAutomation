"""
main.py – Run all three Task Automation scripts in sequence.

Usage:
    python main.py           # run all tasks
    python main.py --task 1  # run only Task 1
    python main.py --task 2  # run only Task 2
    python main.py --task 3  # run only Task 3
"""

import sys
import os
import argparse
import time

# ── Make sub-packages importable without installing ─────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from task1_move_jpg.move_jpg         import move_jpg_files,  save_log
from task2_extract_emails.extract_emails import extract_emails, save_emails
from task3_scrape_title.scrape_title import scrape_multiple, save_results


# ─────────────────────────────────────────────────────────────────────────────
SEPARATOR = "═" * 60


def banner(title: str) -> None:
    print(f"\n{SEPARATOR}")
    print(f"  {title}")
    print(SEPARATOR)


def run_task1() -> None:
    banner("TASK 1 │ Move .jpg Files")

    source = os.path.join(BASE_DIR, "sample_data", "images")
    dest   = os.path.join(BASE_DIR, "outputs",     "jpg_files")
    log    = os.path.join(BASE_DIR, "outputs",     "task1_log.txt")

    print(f"  Source : {source}")
    print(f"  Dest   : {dest}\n")

    result = move_jpg_files(source, dest)
    for line in result["log"]:
        print(f"  {line}")
    save_log(result["log"], log)

    print(f"\n  ✓ Moved {len(result['moved'])} file(s). "
          f"Errors: {len(result['errors'])}")


def run_task2() -> None:
    banner("TASK 2 │ Extract Email Addresses")

    inp  = os.path.join(BASE_DIR, "sample_data", "emails_input", "contacts.txt")
    out  = os.path.join(BASE_DIR, "outputs", "extracted_emails.txt")
    log  = os.path.join(BASE_DIR, "outputs", "task2_log.txt")

    print(f"  Input  : {inp}")
    print(f"  Output : {out}\n")

    result = extract_emails(inp)
    for line in result["log"]:
        print(f"  {line}")

    if result["unique"]:
        save_emails(
            result["unique"],
            out,
            {"total": len(result["emails"]), "duplicates": result["duplicates"]},
        )

    os.makedirs(os.path.dirname(log), exist_ok=True)
    with open(log, "w", encoding="utf-8") as lf:
        lf.write("\n".join(result["log"]) + "\n")
    print(f"  Log saved → {log}")

    print(f"\n  ✓ Found {len(result['unique'])} unique email(s).")


def run_task3() -> None:
    banner("TASK 3 │ Scrape Web Page Titles")

    txt_out  = os.path.join(BASE_DIR, "outputs", "scraped_titles.txt")
    json_out = os.path.join(BASE_DIR, "outputs", "scraped_titles.json")

    from task3_scrape_title.scrape_title import DEFAULT_URLS
    print(f"  URLs   : {len(DEFAULT_URLS)}\n")

    results = scrape_multiple(DEFAULT_URLS)
    print()
    save_results(results, txt_out, json_out)

    ok = sum(1 for r in results if r["success"])
    print(f"\n  ✓ Scraped {ok}/{len(results)} titles successfully.")


# ── CLI ───────────────────────────────────────────────────────────────────────
def main() -> None:
    parser = argparse.ArgumentParser(
        description="CodeAlpha Task 3 – Python Task Automation"
    )
    parser.add_argument(
        "--task",
        type=int,
        choices=[1, 2, 3],
        help="Run only a specific task (1, 2, or 3). Omit to run all.",
    )
    args = parser.parse_args()

    print(f"\n{'╔' + '═'*58 + '╗'}")
    print(f"║{'  CodeAlpha Internship – Task 3: Task Automation':^58}║")
    print(f"{'╚' + '═'*58 + '╝'}")

    t0 = time.perf_counter()

    if args.task == 1 or args.task is None:
        run_task1()
    if args.task == 2 or args.task is None:
        run_task2()
    if args.task == 3 or args.task is None:
        run_task3()

    elapsed = time.perf_counter() - t0
    print(f"\n{SEPARATOR}")
    print(f"  All done in {elapsed:.2f}s  │  Outputs → {BASE_DIR}/outputs/")
    print(SEPARATOR + "\n")


if __name__ == "__main__":
    main()