from collections import Counter

from kenyan_counties import get_all_counties

# Gazetted totals per the IEBC: 47 counties, 290 constituencies, 1450 county assembly wards.
EXPECTED_COUNTIES = 47
EXPECTED_CONSTITUENCIES = 290
EXPECTED_WARDS = 1450


def test_county_count_and_codes():
    counties = get_all_counties()
    assert len(counties) == EXPECTED_COUNTIES
    assert sorted(county.code for county in counties) == list(range(1, 48))


def test_constituency_count_is_290_with_no_duplicates():
    constituency_pairs = [
        (county.name, constituency.name)
        for county in get_all_counties()
        for constituency in county.constituencies
    ]
    assert len(constituency_pairs) == EXPECTED_CONSTITUENCIES
    duplicates = [pair for pair, count in Counter(constituency_pairs).items() if count > 1]
    assert duplicates == [], f"duplicate (county, constituency) pairs: {duplicates}"


def test_ward_count_is_1450_with_no_duplicates():
    ward_triples = [
        (county.name, constituency.name, ward.name)
        for county in get_all_counties()
        for constituency in county.constituencies
        for ward in constituency.wards
    ]
    assert len(ward_triples) == EXPECTED_WARDS
    duplicates = [triple for triple, count in Counter(ward_triples).items() if count > 1]
    assert duplicates == [], f"duplicate (county, constituency, ward) triples: {duplicates}"


def test_ward_names_are_not_all_uppercase():
    # Catches mixed-source imports where some counties were loaded in ALL-CAPS.
    shouting_ward_names = [
        (county.name, constituency.name, ward.name)
        for county in get_all_counties()
        for constituency in county.constituencies
        for ward in constituency.wards
        if ward.name.isupper()
    ]
    assert shouting_ward_names == [], f"ALL-CAPS ward names found: {shouting_ward_names[:10]}"
