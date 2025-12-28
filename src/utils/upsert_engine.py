import json
from pathlib import Path
from typing import Dict


def load_staging_files(staging_dir: Path):
    """
    Read all NDJSON files from the staging directory
    and yield listing records one by one.
    """
    for json_file in staging_dir.rglob("listings.json"):
        with open(json_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    yield json.loads(line)


def build_latest_table(staging_dir: Path) -> Dict[str, Dict]:
    """
    Build a final table by applying upsert logic:
    - listing_id is the primary key
    - keep the record with the latest updated_at
    """
    final_table: Dict[str, Dict] = {}

    for record in load_staging_files(staging_dir):
        listing_id = record["listing_id"]

        # INSERT case: listing_id not seen before
        if listing_id not in final_table:
            final_table[listing_id] = record
            continue

        # UPDATE case: compare updated_at timestamps
        existing = final_table[listing_id]
        if record["updated_at"] > existing["updated_at"]:
            final_table[listing_id] = record

    return final_table
