"""
Lab 7 - Fuzz Testing with Hypothesis
Repo  : L6_L7_12_cloud_storage_tier
Name  : Darshan G S
SRN   : PES1UG24CS138
Sem/Sec: 5th Sem, Section C

Property-based fuzz tests for processor.py. Each function must never raise
an exception, no matter what input it receives. On invalid input it must
return an error message string beginning with "Error:".
"""
import math

from hypothesis import given, settings, strategies as st

from processor import (
    parse_storage_quota,
    compute_compression_ratio,
    lookup_bandwidth_tier_rate,
)

# Inputs of the wrong type: the functions should reject these cleanly too.
non_string_inputs = (
    st.none()
    | st.integers()
    | st.floats(allow_nan=True, allow_infinity=True)
    | st.booleans()
    | st.lists(st.integers(), max_size=3)
    | st.binary(max_size=10)
)


def is_error(result):
    return isinstance(result, str) and result.startswith("Error:")


# ----------------------------------------------------------------------
# 1. parse_storage_quota
# ----------------------------------------------------------------------
@given(st.text() | st.none())
def test_parse_storage_quota_no_crash(s):
    try:
        result = parse_storage_quota(s)
    except Exception as e:
        assert False, (
            f"parse_storage_quota crashed on {s!r} with "
            f"{type(e).__name__}: {e}"
        )
    assert isinstance(result, str)


# Structured fuzzing: text made of digits, signs, dots and unit letters,
# so that Hypothesis reaches the int() conversion and the unit lookup.
@given(st.text(alphabet="0123456789-+._ MGBTKPmgbtkp", max_size=12))
def test_parse_storage_quota_structured_no_crash(s):
    try:
        result = parse_storage_quota(s)
    except Exception as e:
        assert False, (
            f"parse_storage_quota crashed on {s!r} with "
            f"{type(e).__name__}: {e}"
        )
    assert isinstance(result, str)


# Very long digit strings (ValueError above 4300 digits, or OverflowError
# when the int is converted to float).
@settings(max_examples=30, deadline=None)
@given(st.integers(min_value=300, max_value=6000), st.sampled_from(["MB", "GB", "TB"]))
def test_parse_storage_quota_huge_number_no_crash(n_digits, unit):
    s = "9" * n_digits + unit
    try:
        result = parse_storage_quota(s)
    except Exception as e:
        assert False, (
            f"parse_storage_quota crashed on a {n_digits}-digit value with "
            f"{type(e).__name__}: {str(e)[:80]}"
        )
    assert isinstance(result, str)


# Valid inputs must still produce the correct answer.
@given(
    st.integers(min_value=0, max_value=10**9),
    st.sampled_from(["MB", "GB", "TB", "mb", "Gb", "tB"]),
    st.sampled_from(["", " ", "\t"]),
)
def test_parse_storage_quota_valid_values(value, unit, pad):
    multipliers = {"MB": 0.001, "GB": 1.0, "TB": 1000.0}
    expected = f"Quota: {value * multipliers[unit.upper()]:.2f} GB"
    assert parse_storage_quota(f"{pad}{value}{unit}{pad}") == expected


# ----------------------------------------------------------------------
# 2. compute_compression_ratio
# ----------------------------------------------------------------------
@given(st.text() | st.none())
def test_compute_compression_ratio_safe(s):
    try:
        result = compute_compression_ratio(s)
    except Exception as e:
        assert False, (
            f"compute_compression_ratio crashed on {s!r} with "
            f"{type(e).__name__}: {e}"
        )
    assert isinstance(result, (float, str))


# Structured fuzzing with real numbers, including 0, negatives, nan and inf.
# A successful result must be a finite, non-negative ratio.
@given(
    st.floats(allow_nan=True, allow_infinity=True),
    st.floats(allow_nan=True, allow_infinity=True),
)
def test_compute_compression_ratio_numeric_pairs(raw, comp):
    s = f"{raw}:{comp}"
    try:
        result = compute_compression_ratio(s)
    except Exception as e:
        assert False, (
            f"compute_compression_ratio crashed on {s!r} with "
            f"{type(e).__name__}: {e}"
        )
    if not is_error(result):
        assert isinstance(result, float)
        assert math.isfinite(result), f"non-finite ratio {result} for {s!r}"
        assert result >= 0, f"negative ratio {result} for {s!r}"


# Valid inputs must still produce the correct answer.
@given(
    st.integers(min_value=0, max_value=10**12),
    st.integers(min_value=1, max_value=10**12),
)
def test_compute_compression_ratio_valid_values(raw, comp):
    assert compute_compression_ratio(f"{raw}:{comp}") == round(raw / comp, 2)


# ----------------------------------------------------------------------
# 3. lookup_bandwidth_tier_rate
# ----------------------------------------------------------------------
@given(st.text() | st.none())
def test_lookup_bandwidth_tier_rate_safe(s):
    try:
        result = lookup_bandwidth_tier_rate(s)
    except Exception as e:
        assert False, (
            f"lookup_bandwidth_tier_rate crashed on {s!r} with "
            f"{type(e).__name__}: {e}"
        )
    assert isinstance(result, (float, str))


# Valid tier names (any case, any suffix, surrounding spaces) must map
# to the correct rate.
@given(
    st.sampled_from([("HOT", 0.08), ("COL", 0.05), ("ARC", 0.02)]),
    st.text(alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZ_", max_size=8),
    st.booleans(),
)
def test_lookup_bandwidth_tier_rate_valid_values(tier, suffix, lower):
    prefix, rate = tier
    name = prefix + suffix
    if lower:
        name = name.lower()
    assert lookup_bandwidth_tier_rate(f"  {name} ") == rate


# ----------------------------------------------------------------------
# Wrong input types for all three functions
# ----------------------------------------------------------------------
@given(non_string_inputs)
def test_all_functions_reject_non_string_inputs(value):
    for fn in (parse_storage_quota, compute_compression_ratio, lookup_bandwidth_tier_rate):
        try:
            result = fn(value)
        except Exception as e:
            assert False, (
                f"{fn.__name__} crashed on {value!r} with "
                f"{type(e).__name__}: {e}"
            )
        assert is_error(result), f"{fn.__name__} accepted {value!r}"
