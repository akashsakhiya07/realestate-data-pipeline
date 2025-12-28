from typing import Dict


def to_bool(value: str) -> bool:
    return value.strip().lower() == "true"


def to_int(value: str | None) -> int | None:
    if value is None or value == "":
        return None
    return int(value)


def normalize_config(raw: Dict) -> Dict:
    """
    Convert raw CSV row into a validated, typed config dict
    """
    if not to_bool(raw["enabled"]):
        return None

    # Must have either (city + state) OR zip
    if not (
        (raw["city"] and raw["state"])
        or raw["zip"]
    ):
        raise ValueError(f"Invalid config location: {raw}")

    if not (to_bool(raw["for_sale"]) or to_bool(raw["for_rent"])):
        raise ValueError(f"Config must be for sale or rent: {raw}")

    return {
        "config_id": raw["config_id"],
        "source": raw["source"],
        "city": raw["city"] or None,
        "state": raw["state"] or None,
        "zip": raw["zip"] or None,
        "min_price": to_int(raw["min_price"]),
        "max_price": to_int(raw["max_price"]),
        "min_beds": to_int(raw["min_beds"]),
        "for_sale": to_bool(raw["for_sale"]),
        "for_rent": to_bool(raw["for_rent"]),
        "last_n_days": to_int(raw["last_n_days"]),
        "notes": raw["notes"],
    }
