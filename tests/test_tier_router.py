from content_engine.utils.tier_router import ExtractionTier, select_tier


def test_tier_router_boundaries():
    assert select_tier(10_000) == ExtractionTier.TIER1
    assert select_tier(39_999) == ExtractionTier.TIER1
    assert select_tier(40_000) == ExtractionTier.TIER2
    assert select_tier(100_000) == ExtractionTier.TIER2
    assert select_tier(100_001) == ExtractionTier.TIER3
