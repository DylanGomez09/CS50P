import os
import sys
import time
from pathlib import Path
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# --- CS50P REQUIRED TESTABLE FUNCTIONS ---

def categorize_file(filename: str, size_bytes: int, last_modified_days: int) -> str:
    """
    Categorizes a file based on its name/extension, size, and last modification age.
    Returns: 'DEV_ARTIFACT', 'TEMP_LOG', 'STALE_DOWNLOAD', 'LARGE_FILE', or 'SAFE_KEEP'
    """
    lower_name = filename.lower()

    # Developer build artifacts and cache
    dev_patterns = [".pyc", ".pyo", ".pyd", ".map"]
    dev_names = ["package-lock.json", "yarn.lock", ".ds_store", "thumbs.db"]
    if any(lower_name.endswith(ext) for ext in dev_patterns) or lower_name in dev_names:
        return "DEV_ARTIFACT"

    # Temporary files, logs, and memory dumps
    temp_exts = [".tmp", ".temp", ".log", ".bak", ".dmp", ".old"]
    if any(lower_name.endswith(ext) for ext in temp_exts):
        return "TEMP_LOG"

    # Stale installers or archives older than 30 days
    stale_exts = [".iso", ".dmg", ".pkg", ".tar.gz"]
    if any(lower_name.endswith(ext) for ext in stale_exts) and last_modified_days >= 30:
        return "STALE_DOWNLOAD"

    # Files larger than 100MB unmodified for at least 14 days
    if size_bytes >= 100 * 1024 * 1024 and last_modified_days >= 14:
        return "LARGE_FILE"

    return "SAFE_KEEP"


def human_readable_size(size_bytes: int) -> str:
    """
    Converts raw bytes to a human-readable string with units (B, KB, MB, GB, TB).
    Raises ValueError on negative input.
    """
    if not isinstance(size_bytes, (int, float)) or size_bytes < 0:
        raise ValueError("Size cannot be negative or invalid")

    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    size = float(size_bytes)
    unit_index = 0

    while size >= 1024.0 and unit_index < len(units) - 1:
        size /= 1024.0
        unit_index += 1

    if unit_index == 0:
        return f"{int(size)} B"
    return f"{size:.2f} {units[unit_index]}"


def aggregate_clutter_stats(file_records: list) -> dict:
    """
    Aggregates list of file dictionaries containing 'size' and 'category'.
    Returns total space, breakdown by category, and percentage distribution.
    """
    summary = {
        "total_bytes": 0,
        "total_files": len(file_records),
        "categories": {
            "DEV_ARTIFACT": {"count": 0, "bytes": 0},
            "TEMP_LOG": {"count": 0, "bytes": 0},
            "STALE_DOWNLOAD": {"count": 0, "bytes": 0},
            "LARGE_FILE": {"count": 0, "bytes": 0},
            "SAFE_KEEP": {"count": 0, "bytes": 0},
        }
    }

    for record in file_records:
        cat = record.get("category", "SAFE_KEEP")
        size = record.get("size", 0)
        summary["total_bytes"] += size

        if cat in summary["categories"]:
            summary["categories"][cat]["count"] += 1
            summary["categories"][cat]["bytes"] += size

    total = summary["total_bytes"]
    for cat_data in summary["categories"].values():
        cat_data["percentage"] = round((cat_data["bytes"] / total * 100), 2) if total > 0 else 0.0

    return summary


# --- SCANNER UTILITIES ---

def scan_target_directory(directory_path: str) -> list:
    results = []
    base_path = Path(directory_path).resolve()
    if not base_path.exists() or not base_path.is_dir():
        return results

    current_time = time.time()

    for root, _, files in os.walk(base_path):
        for f in files:
            full_path = Path(root) / f
            try:
                stat = full_path.stat()
                size = stat.st_size
                mod_days = int((current_time - stat.st_mtime) / (24 * 3600))
                category = categorize_file(f, size, mod_days)

                results.append({
                    "path": str(full_path),
                    "filename": f,
                    "size": size,
                    "readable_size": human_readable_size(size),
                    "modified_days": mod_days,
                    "category": category,
                })
            except (PermissionError, FileNotFoundError):
                continue

    return results


# --- FLASK APP ROUTES ---

@app.route("/", methods=["GET", "POST"])
def index():
    default_dir = str(Path.cwd())
    scan_results = []
    stats = aggregate_clutter_stats([])
    selected_path = default_dir

    if request.method == "POST":
        target = request.form.get("directory", "").strip()
        if target and Path(target).is_dir():
            selected_path = target
            scan_results = scan_target_directory(selected_path)
            stats = aggregate_clutter_stats(scan_results)

    return render_template(
        "index.html",
        directory=selected_path,
        files=scan_results,
        stats=stats,
        total_readable=human_readable_size(stats["total_bytes"]),
    )


@app.route("/delete", methods=["POST"])
def delete_files():
    data = request.get_json() or {}
    file_paths = data.get("paths", [])
    deleted_count = 0
    freed_bytes = 0

    for path_str in file_paths:
        try:
            target = Path(path_str).resolve()
            if target.is_file() and target.exists():
                size = target.stat().st_size
                target.unlink()
                deleted_count += 1
                freed_bytes += size
        except (PermissionError, FileNotFoundError):
            continue

    return jsonify({
        "success": True,
        "deleted_count": deleted_count,
        "freed_bytes": freed_bytes,
        "freed_readable": human_readable_size(freed_bytes),
    })


# --- ENTRY POINT ---

def main():
    print("Starting DiskClutter Web Analyzer on http://127.0.0.1:5000 ...")
    app.run(host="0.0.0.0", port=5000, debug=False)


if __name__ == "__main__":
    main()
