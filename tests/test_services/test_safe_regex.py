"""Tests for the linear-time regex engine of categorization rules."""

import time

import pytest
from budgie.services import safe_regex
from budgie.services.categorizer import regex_matches

# Far above what a linear search needs, far below what backtracking takes.
MAX_SECONDS = 1.0


@pytest.mark.parametrize("pattern", [r"(a+)+$", r"(?:a?){300}$"])
def test_search_time_is_bounded(pattern: str) -> None:
    text = "a" * safe_regex.MAX_SEARCHED_LENGTH * 100 + "!"
    start = time.perf_counter()
    regex_matches(pattern, text)
    regex_matches(pattern, "a" * 40 + "!")
    assert time.perf_counter() - start < MAX_SECONDS


@pytest.mark.parametrize(
    ("pattern", "value", "expected"),
    [
        (r"^edf\s+\d+", "EDF 12345", True),
        (r"^edf\s+\d+", "PRLV EDF 12345", False),
        (r"(shop|store) \d{2,4}$", "MY STORE 123", True),
        (r"café", "LE CAFÉ DU COIN", True),
        (r"shop", "\ud800 shop", True),
    ],
)
def test_search(pattern: str, value: str, expected: bool) -> None:
    assert safe_regex.search(pattern, value) is expected


def test_only_the_start_of_the_text_is_searched() -> None:
    padding = "x" * safe_regex.MAX_SEARCHED_LENGTH
    assert not safe_regex.search("shop", padding + "shop")


@pytest.mark.parametrize("pattern", [r"(unclosed", r"a(?!b)", r"(a)\1", r"(.{99}){99}"])
def test_unusable_pattern(pattern: str) -> None:
    with pytest.raises(ValueError, match="Invalid or unsupported regex"):
        safe_regex.check_pattern(pattern)
    # A rule stored before this validation existed is skipped, not raised.
    assert regex_matches(pattern, "aa") is False
