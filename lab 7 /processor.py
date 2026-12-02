"""
Lab 7 - Fuzz Testing with Hypothesis (FIXED processor)
Repo  : L6_L7_12_cloud_storage_tier
Name  : Darshan G S
SRN   : PES1UG24CS138
Sem/Sec: 5th Sem, Section C

All three functions validate their input and never raise an exception.
On invalid input they return a message string that starts with "Error:".
"""
import math
import re

# Valid quota: optional spaces, 1-15 ASCII digits, a 2-letter unit, optional spaces.
# Using [0-9] (not \d) rejects Unicode digits, and the 15-digit cap stops
# huge values that overflow when converted to float.
QUOTA_PATTERN = re.compile(r"\s*([0-9]{1,15})\s*([A-Za-z]{2})\s*")
QUOTA_MULTIPLIERS = {
    "MB": 0.001,
    "GB": 1.0,
    "TB": 1000.0,
}

TIER_RATES = {
    "HOT": 0.08,
    "COL": 0.05,
    "ARC": 0.02,
}

MAX_INPUT_LENGTH = 100


def parse_storage_quota(quota_str):
    """
    Parses storage quota string with unit suffix into Gigabytes (GB).
    Expected format: '<digits><2-letter unit>' (e.g. '500MB', '20GB', '2TB').
    Returns "Quota: <x> GB" on success, or an "Error: ..." string on bad input.
    """
    if not isinstance(quota_str, str):
        return "Error: quota must be a string"
    if len(quota_str) > MAX_INPUT_LENGTH:
        return "Error: quota input is too long"

    match = QUOTA_PATTERN.fullmatch(quota_str)
    if match is None:
        return "Error: invalid quota format, expected e.g. 500MB, 20GB or 2TB"

    value = int(match.group(1))
    unit = match.group(2).upper()
    if unit not in QUOTA_MULTIPLIERS:
        return f"Error: unsupported unit '{unit}', use MB, GB or TB"

    gb_total = value * QUOTA_MULTIPLIERS[unit]
    return f"Quota: {gb_total:.2f} GB"


def compute_compression_ratio(size_metric_str):
    """
    Computes compression ratio: raw_bytes / compressed_bytes.
    Expected format: 'raw_bytes:compressed_bytes' (e.g. '1024:256').
    Returns the ratio rounded to 2 decimals (float) on success,
    or an "Error: ..." string on bad input.
    """
    if not isinstance(size_metric_str, str):
        return "Error: size metric must be a string"
    if len(size_metric_str) > MAX_INPUT_LENGTH:
        return "Error: size metric input is too long"

    parts = size_metric_str.split(":")
    if len(parts) != 2:
        return "Error: expected format raw_bytes:compressed_bytes (e.g. 1024:256)"

    raw_str, comp_str = parts
    try:
        raw_bytes = float(raw_str)
        comp_bytes = float(comp_str)
    except ValueError:
        return "Error: byte sizes must be numbers"

    if not (math.isfinite(raw_bytes) and math.isfinite(comp_bytes)):
        return "Error: byte sizes must be finite numbers (no nan/inf)"
    if raw_bytes < 0:
        return "Error: raw bytes cannot be negative"
    if comp_bytes <= 0:
        return "Error: compressed bytes must be greater than zero"

    ratio = raw_bytes / comp_bytes
    if not math.isfinite(ratio):
        return "Error: compression ratio is too large to represent"
    return round(ratio, 2)


def lookup_bandwidth_tier_rate(tier_descriptor):
    """
    Looks up rate per GB for egress traffic using the first 3 letters of the tier name.
    Returns the rate (float) on success, or an "Error: ..." string on bad input.
    """
    if not isinstance(tier_descriptor, str):
        return "Error: tier descriptor must be a string"
    if len(tier_descriptor) > MAX_INPUT_LENGTH:
        return "Error: tier descriptor is too long"

    cleaned = tier_descriptor.strip()
    if len(cleaned) < 3:
        return "Error: tier descriptor must have at least 3 letters"

    prefix = cleaned[:3].upper()
    if prefix not in TIER_RATES:
        return f"Error: unknown tier '{cleaned[:3]}', use HOT, COLD or ARCHIVE"
    return TIER_RATES[prefix]


def main():
    print("==== Running parse_storage_quota ====")
    q_input = input("Enter quota (e.g. 500MB, 10GB, 2TB): ")
    print(parse_storage_quota(q_input))

    print("\n==== Running compute_compression_ratio ====")
    c_input = input("Enter raw:compressed bytes (e.g. 1024:256): ")
    ratio = compute_compression_ratio(c_input)
    if isinstance(ratio, str):
        print(ratio)
    else:
        print("Compression Ratio:", ratio)

    print("\n==== Running lookup_bandwidth_tier_rate ====")
    t_input = input("Enter tier descriptor (e.g. HOT_TIER, COLD, ARCHIVE): ")
    rate = lookup_bandwidth_tier_rate(t_input)
    if isinstance(rate, str):
        print(rate)
    else:
        print("Rate per GB: $", rate)


if __name__ == "__main__":
    main()
