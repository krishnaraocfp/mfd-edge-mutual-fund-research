from data.scheme_master import classify

def test_debt_excluded():
    assert classify(1, "ABC Corporate Bond Fund - Regular Plan - Growth")["mapping_status"] == "EXCLUDE"

def test_direct_excluded():
    assert classify(2, "ABC Flexi Cap Fund - Direct Plan - Growth")["mapping_status"] == "EXCLUDE"

def test_regular_growth_needs_metadata_verification():
    r = classify(3, "ABC Flexi Cap Fund - Regular Plan - Growth")
    assert r["plan"] == "Regular" and r["option"] == "Growth"
    assert r["mapping_status"] == "REVIEW"

def test_hybrid_not_excluded_for_debt_holdings():
    assert classify(4, "ABC Aggressive Hybrid Fund - Regular Plan - Growth")["mapping_status"] == "REVIEW"
