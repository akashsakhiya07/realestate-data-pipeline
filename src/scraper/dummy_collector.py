import random
from datetime import datetime, date
from typing import List, Dict


STATUSES = ["active", "pending", "sold"]


def generate_dummy_listings(
    config: Dict,
    count: int = 5,
    existing_ids: List[str] | None = None,
) -> List[Dict]:
    """
    Generate dummy listings.
    If existing_ids are provided, some listings will reuse them
    to simulate updates (price/status changes).
    """
    listings = []
    existing_ids = existing_ids or []

    for i in range(count):
        # Decide whether this is an update or a new insert
        if existing_ids and random.random() < 0.5:
            listing_id = random.choice(existing_ids)
        else:
            listing_id = f"{config['config_id']}-{random.randint(100000, 999999)}"

        listing = {
            "listing_id": listing_id,
            "source": config["source"],
            "region": config["city"] or config["zip"],
            "ingest_date": date.today().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),

            # Changed values simulate updates
            "price": random.randint(
                config["min_price"] or 100000,
                config["max_price"] or 1500000
            ),
            "beds": random.randint(config["min_beds"] or 1, 5),
            "status": random.choice(STATUSES),

            "city": config["city"],
            "state": config["state"],
            "zip": config["zip"],
        }

        listings.append(listing)

    return listings