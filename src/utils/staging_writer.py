import json
from pathlib import Path
from typing import List, Dict


def write_listings_to_staging(
    listings: List[Dict],
    base_dir: Path,
):
    """
    Write listings to a local staging directory using
    date and region-based partitioning.

    Folder structure:
      data/staging/dt=YYYY-MM-DD/region=XYZ/listings.json
    """
    for item in listings:
        ingest_date = item["ingest_date"]
        region = item["region"]

        # Build partition path
        partition_dir = (
            base_dir
            / f"dt={ingest_date}"
            / f"region={region}"
        )

        # Ensure directories exist
        partition_dir.mkdir(parents=True, exist_ok=True)

        file_path = partition_dir / "listings.json"

        # Append listing as JSON line (newline-delimited JSON)
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(item))
            f.write("\n")