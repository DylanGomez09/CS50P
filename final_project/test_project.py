import pytest
from project import categorize_file, human_readable_size, aggregate_clutter_stats


def test_categorize_file():
    # Dev artifacts
    assert categorize_file("app.pyc", 1024, 1) == "DEV_ARTIFACT"
    assert categorize_file("package-lock.json", 5000, 5) == "DEV_ARTIFACT"
    assert categorize_file(".DS_Store", 6000, 0) == "DEV_ARTIFACT"

    # Temp and log files
    assert categorize_file("error.log", 2048, 2) == "TEMP_LOG"
    assert categorize_file("cache.tmp", 4096, 0) == "TEMP_LOG"
    assert categorize_file("backup.bak", 8192, 10) == "TEMP_LOG"

    # Stale download installers
    assert categorize_file("ubuntu.iso", 1000000, 31) == "STALE_DOWNLOAD"
    assert categorize_file("installer.pkg", 1000000, 30) == "STALE_DOWNLOAD"
    assert categorize_file("fresh.iso", 1000000, 10) == "SAFE_KEEP"

    # Large files unmodified
    one_hundred_mb = 100 * 1024 * 1024
    assert categorize_file("dataset.csv", one_hundred_mb, 15) == "LARGE_FILE"
    assert categorize_file("dataset.csv", one_hundred_mb - 1, 15) == "SAFE_KEEP"
    assert categorize_file("recent_movie.mkv", 200 * 1024 * 1024, 2) == "SAFE_KEEP"

    # Normal files
    assert categorize_file("document.pdf", 50000, 100) == "SAFE_KEEP"
    assert categorize_file("photo.png", 2000000, 5) == "SAFE_KEEP"


def test_human_readable_size():
    assert human_readable_size(0) == "0 B"
    assert human_readable_size(500) == "500 B"
    assert human_readable_size(1024) == "1.00 KB"
    assert human_readable_size(1536) == "1.50 KB"
    assert human_readable_size(1048576) == "1.00 MB"
    assert human_readable_size(1073741824) == "1.00 GB"

    with pytest.raises(ValueError):
        human_readable_size(-1)
    with pytest.raises(ValueError):
        human_readable_size("invalid")


def test_aggregate_clutter_stats():
    sample_records = [
        {"size": 1024, "category": "DEV_ARTIFACT"},
        {"size": 2048, "category": "TEMP_LOG"},
        {"size": 1024, "category": "TEMP_LOG"},
        {"size": 4096, "category": "SAFE_KEEP"},
    ]
    stats = aggregate_clutter_stats(sample_records)

    assert stats["total_files"] == 4
    assert stats["total_bytes"] == 8192

    # Verify counts
    assert stats["categories"]["DEV_ARTIFACT"]["count"] == 1
    assert stats["categories"]["DEV_ARTIFACT"]["bytes"] == 1024
    assert stats["categories"]["TEMP_LOG"]["count"] == 2
    assert stats["categories"]["TEMP_LOG"]["bytes"] == 3072
    assert stats["categories"]["SAFE_KEEP"]["count"] == 1
    assert stats["categories"]["SAFE_KEEP"]["bytes"] == 4096

    # Verify percentages
    assert stats["categories"]["DEV_ARTIFACT"]["percentage"] == 12.5
    assert stats["categories"]["TEMP_LOG"]["percentage"] == 37.5
    assert stats["categories"]["SAFE_KEEP"]["percentage"] == 50.0

    # Empty case
    empty_stats = aggregate_clutter_stats([])
    assert empty_stats["total_files"] == 0
    assert empty_stats["total_bytes"] == 0
    assert empty_stats["categories"]["DEV_ARTIFACT"]["percentage"] == 0.0
