from life_expectancy.region import Region


def test_all_region_codes_that_correspond_to_countries_are_two_letters():
    for r in Region.get_countries():
        assert len(r) == 2
