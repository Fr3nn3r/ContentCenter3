from __future__ import annotations


class ExtractionTier(str):
    TIER1 = "tier1"
    TIER2 = "tier2"
    TIER3 = "tier3"


def select_tier(char_count: int) -> ExtractionTier:
    if char_count < 40_000:
        return ExtractionTier.TIER1
    if char_count <= 100_000:
        return ExtractionTier.TIER2
    return ExtractionTier.TIER3
