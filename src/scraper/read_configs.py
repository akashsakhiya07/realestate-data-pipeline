import csv
import sys
from pathlib import Path
from collections import defaultdict

# Add project root to Python path for imports
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_ROOT))

from src.utils.config_loader import normalize_config
from src.scraper.dummy_collector import generate_dummy_listings
from src.utils.staging_writer import write_listings_to_staging

CONFIG_PATH = PROJECT_ROOT / "configs" / "search_configs.csv"
STAGING_DIR = PROJECT_ROOT / "data" / "staging"


def load_configs():
    configs = []
    with open(CONFIG_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            cfg = normalize_config(row)
            if cfg:
                configs.append(cfg)
    return configs


if __name__ == "__main__":
    configs = load_configs()
    print(f"Valid configs loaded: {len(configs)}")

    # ---------- FIRST RUN ----------
    first_run_listings = []
    ids_by_region = defaultdict(list)

    for cfg in configs:
        listings = generate_dummy_listings(cfg, count=3)
        first_run_listings.extend(listings)

        for item in listings:
            ids_by_region[item["region"]].append(item["listing_id"])

    write_listings_to_staging(
        listings=first_run_listings,
        base_dir=STAGING_DIR,
    )

    print(f"First run listings: {len(first_run_listings)}")

    # ---------- SECOND RUN ----------
    second_run_listings = []

    for cfg in configs:
        region = cfg["city"] or cfg["zip"]
        existing_ids = ids_by_region.get(region, [])

        listings = generate_dummy_listings(
            cfg,
            count=3,
            existing_ids=existing_ids,
        )
        second_run_listings.extend(listings)

    write_listings_to_staging(
        listings=second_run_listings,
        base_dir=STAGING_DIR,
    )

    print(f"Second run listings: {len(second_run_listings)}")
    print("Second run written to staging (updates + inserts simulated).")

    # ---------- BUILD FINAL TABLE (UPSERT SIMULATION) ----------
    from src.utils.upsert_engine import build_latest_table

    final_table = build_latest_table(STAGING_DIR)

    print("\nFinal table size (unique listings):", len(final_table))

    # Print a few sample records
    print("\nSample final records:")
    for i, record in enumerate(final_table.values()):
        if i >= 5:
            break
        print(record)
