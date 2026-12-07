# DiskClutter Analyzer

#### Video Demo: [https://youtu.be/HMaG4gi7l2c](https://youtu.be/HMaG4gi7l2c)

#### Description:
**DiskClutter Analyzer** is a web-based disk space auditing and file classification tool built with Python and Flask. It was designed to solve a ubiquitous problem faced by developers and power users: storage drives filling up with redundant build artifacts, compilation caches, forgotten log dumps, and outdated installers that accumulate invisibly across nested project folders.

Rather than running opaque, aggressive cleanup scripts or manually combing through directories using terminal commands, DiskClutter Analyzer provides an interactive graphical interface to inspect directories, categorize clutter into well-defined segments, inspect candidate files, and purge them selectively.

---

### Key Features & Design Philosophy

1. **Deterministic Rule-Based Categorization:**
   Instead of relying on heavy black-box heuristics or external background daemons, the system applies transparent, deterministic classification rules based on file extensions, names, byte sizes, and modification timestamps.

   Categories identified:
   - `DEV_ARTIFACT`: Python compilation caches (`.pyc`, `.pyo`), source maps (`.map`), and OS-generated metadata (`.DS_Store`, `Thumbs.db`).
   - `TEMP_LOG`: Transient runtime files and diagnostic archives (`.tmp`, `.log`, `.bak`, `.dmp`).
   - `STALE_DOWNLOAD`: Bulky operating system or package installers (`.iso`, `.pkg`, `.dmg`) untouched for more than 30 days.
   - `LARGE_FILE`: Uncompressed assets or large data blobs exceeding 100 megabytes unmodified for at least 14 days.
   - `SAFE_KEEP`: Standard documents, production source code, and assets that should not be touched.

2. **Decoupled Architecture for Reliable Unit Testing:**
   Following CS50P guidelines, the core analytical engine does not depend on the web layer or live filesystem states during testing. All calculations—such as classification tags, byte-to-human-readable unit conversions, and statistical aggregations—are implemented as pure, top-level functions in `project.py`.

3. **Visual Dashboard with Dark Mode UI:**
   The presentation layer uses Flask, Jinja2, and Tailwind CSS. It highlights category breakdowns with clean color badges, displays relative metrics, and provides an actionable table with multi-select checkboxes for deletion.

---

### Core Functions in `project.py`

* `categorize_file(filename: str, size_bytes: int, last_modified_days: int) -> str`
  Evaluates a single file record against classification policies and returns one of the five category strings. It normalizes filenames to lowercase and uses exact matching and extension checks.

* `human_readable_size(size_bytes: int) -> str`
  Converts raw non-negative integer bytes into human-friendly strings with appropriate standard units (`B`, `KB`, `MB`, `GB`, `TB`). It formats numbers with two decimal places and handles exact powers of 1024 gracefully while raising `ValueError` on negative values.

* `aggregate_clutter_stats(file_records: list) -> dict`
  Iterates through a collection of file metadata dictionaries and compiles aggregate metrics: overall storage consumption, total file counts, per-category byte counts, and per-category percentages relative to the total scan.

---

### Project File Structure

```text
final_project/
├── project.py          # Core logic, scanner, Flask endpoints, and main entrypoint
├── test_project.py     # Comprehensive pytest unit tests covering all 3 required functions
├── requirements.txt    # Application dependencies (Flask, pytest)
├── README.md           # Project documentation and architectural overview
└── templates/
    └── index.html      # Responsive web template built with Tailwind CSS
