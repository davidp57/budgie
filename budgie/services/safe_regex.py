r"""Regular expressions written by users, matched in linear time.

Categorization rules are matched by RE2, whose running time grows linearly
with the text whatever the pattern, never by :mod:`re`.

RE2 differs from :mod:`re` on a few points: no look-around, backreference,
possessive quantifier or ``\Z``; ``\d``, ``\w``, ``\s`` and ``\b`` are
ASCII-only; ``{,n}`` is literal text (write ``{0,n}``).
"""

from __future__ import annotations

import re2

# Memory budget of one compiled pattern.  Patterns are at most 100 characters
# long, but counted repetitions can expand into very large programs: RE2
# refuses to compile those that do not fit.
_MAX_PATTERN_MEMORY_BYTES = 64 * 1024

# Only the start of the text is searched.  Stored memos are at most this long,
# but the text of a categorization request is not bounded.
MAX_SEARCHED_LENGTH = 500


def _options() -> re2.Options:
    options = re2.Options()
    options.case_sensitive = False
    options.log_errors = False
    options.max_mem = _MAX_PATTERN_MEMORY_BYTES
    return options


_OPTIONS = _options()


def check_pattern(pattern: str) -> None:
    """Check that a pattern can be used in a rule.

    Args:
        pattern: Regular expression to check.

    Raises:
        ValueError: If RE2 cannot compile the pattern: syntax error,
            unsupported construct, or pattern too large once expanded.
    """
    try:
        re2.compile(pattern, _OPTIONS)
    except re2.error as exc:
        reason = exc.args[0] if exc.args else "unknown error"
        if isinstance(reason, bytes):
            reason = reason.decode("utf-8", "replace")
        raise ValueError(
            f"Invalid or unsupported regex pattern: {reason}. Look-around, "
            "backreferences and very large repetitions are not supported."
        ) from exc


def search(pattern: str, value: str) -> bool:
    """Tell whether *pattern* is found in *value*, ignoring case.

    Args:
        pattern: Regular expression accepted by :func:`check_pattern`.
        value: Text to search; only its first :data:`MAX_SEARCHED_LENGTH`
            characters are considered.

    Returns:
        ``True`` if the pattern is found.

    Raises:
        ValueError: If the pattern cannot be used in a rule.
    """
    check_pattern(pattern)
    # Encoded here so that a lone surrogate, which JSON allows, cannot raise.
    text = value[:MAX_SEARCHED_LENGTH].encode("utf-8", "replace")
    return re2.search(pattern, text, _OPTIONS) is not None
