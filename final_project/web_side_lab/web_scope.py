"""
Scope validation for Partner B's web security scanners.

Only the authorized Juice Shop container may be contacted.
"""

WEB_TARGET = "172.30.0.20"
WEB_PORT = 3000

ALLOWED_TARGETS = frozenset({WEB_TARGET})


def require_web_target(target: str) -> None:
    """
    Refuse any target that is not an exact authorized IP.

    Validation occurs before any network communication.
    """

    if type(target) is not str or target not in ALLOWED_TARGETS:

        raise ValueError(
            f"Refused: {target!r} is outside the "
            "authorized web lab scope."
        )