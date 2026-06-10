"""
TASK 1: Move all .jpg files from a source folder to a destination folder.
Concepts Used: os, shutil, file handling
"""

import os
import shutil
from datetime import datetime


def move_jpg_files(source_folder: str, dest_folder: str) -> dict:
    """
    Move all .jpg / .jpeg files from source_folder to dest_folder.

    Args:
        source_folder: Path to the folder containing mixed files.
        dest_folder:   Path to the destination folder (created if needed).

    Returns:
        A dict with keys 'moved', 'skipped', 'errors', and 'log'.
    """
    result = {"moved": [], "skipped": [], "errors": [], "log": []}

    # ── Validate source ──────────────────────────────────────────────────────
    if not os.path.exists(source_folder):
        msg = f"[ERROR] Source folder not found: {source_folder}"
        result["log"].append(msg)
        result["errors"].append(msg)
        return result

    # ── Create destination if it doesn't exist ────────────────────────────────
    os.makedirs(dest_folder, exist_ok=True)
    result["log"].append(f"[INFO]  Destination folder ready: {dest_folder}")

    # ── Scan source folder ────────────────────────────────────────────────────
    all_files = [
        f for f in os.listdir(source_folder)
        if os.path.isfile(os.path.join(source_folder, f))
    ]
    jpg_files = [f for f in all_files if f.lower().endswith((".jpg", ".jpeg"))]
    other_files = [f for f in all_files if f not in jpg_files]

    result["log"].append(
        f"[INFO]  Found {len(all_files)} file(s) total  |  "
        f"{len(jpg_files)} JPG(s)  |  {len(other_files)} other(s)"
    )

    if not jpg_files:
        result["log"].append("[WARN]  No .jpg / .jpeg files found. Nothing to move.")
        return result

    # ── Move each JPG ─────────────────────────────────────────────────────────
    for filename in sorted(jpg_files):
        src_path  = os.path.join(source_folder, filename)
        dest_path = os.path.join(dest_folder,   filename)

        # Handle filename collision: append timestamp suffix
        if os.path.exists(dest_path):
            name, ext = os.path.splitext(filename)
            timestamp  = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename   = f"{name}_{timestamp}{ext}"
            dest_path  = os.path.join(dest_folder, filename)
            result["log"].append(f"[WARN]  Name conflict – renaming to: {filename}")

        try:
            shutil.move(src_path, dest_path)
            result["moved"].append(filename)
            result["log"].append(f"[OK]    Moved  → {filename}")
        except Exception as exc:
            msg = f"[ERROR] Could not move '{filename}': {exc}"
            result["errors"].append(msg)
            result["log"].append(msg)

    # ── Summary ───────────────────────────────────────────────────────────────
    result["log"].append("─" * 50)
    result["log"].append(
        f"[DONE]  Moved: {len(result['moved'])}  |  "
        f"Errors: {len(result['errors'])}"
    )
    for f in other_files:
        result["skipped"].append(f)

    return result


def save_log(log_lines: list, log_path: str) -> None:
    """Write log lines to a text file."""
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "w") as fh:
        fh.write("\n".join(log_lines) + "\n")
    print(f"Log saved → {log_path}")


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    BASE = os.path.dirname(os.path.abspath(__file__))

    SOURCE_FOLDER = os.path.join(BASE, "..", "sample_data", "images")
    DEST_FOLDER   = os.path.join(BASE, "..", "outputs",     "jpg_files")
    LOG_FILE      = os.path.join(BASE, "..", "outputs",     "task1_log.txt")

    print("=" * 55)
    print("  TASK 1 – Move JPG Files")
    print("=" * 55)
    print(f"  Source : {SOURCE_FOLDER}")
    print(f"  Dest   : {DEST_FOLDER}")
    print()

    result = move_jpg_files(SOURCE_FOLDER, DEST_FOLDER)

    for line in result["log"]:
        print(line)

    save_log(result["log"], LOG_FILE)

    print()
    if result["skipped"]:
        print(f"  Files left in source (non-JPG): {', '.join(result['skipped'])}")
