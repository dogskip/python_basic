import unittest

from list.list1 import (
    REGIONS,
    build_city_data,
    build_local_details,
    format_area_block,
    format_local_details,
)


class BuildCityDataTests(unittest.TestCase):
    def test_capital_area_slices_first_three(self):
        data = build_city_data(REGIONS, ["a", "b", "c", "d"])
        capital = data[0]
        self.assertEqual(capital[0], "수도권")
        self.assertEqual(capital[1], [REGIONS[0:3], ["a", "b", "c"]])

    def test_youngnam_area_wraps_single_city(self):
        data = build_city_data(REGIONS, ["a", "b", "c", "d"])
        youngnam = data[1]
        self.assertEqual(youngnam[1], [[REGIONS[3]], ["d"]])

    def test_all_cities_area_keeps_full_lists(self):
        data = build_city_data(REGIONS, ["a", "b", "c", "d"])
        all_cities = data[2]
        self.assertEqual(all_cities[1], [REGIONS, ["a", "b", "c", "d"]])


class BuildLocalDetailsTests(unittest.TestCase):
    def test_maps_each_region_to_spot_and_feature(self):
        details = build_local_details(["서울", "부산"], ["남산", "해운대"], ["한강", "광안대교"])
        self.assertEqual(details["서울"], ["남산", "한강"])
        self.assertEqual(details["부산"], ["해운대", "광안대교"])

    def test_returns_empty_dict_for_empty_inputs(self):
        self.assertEqual(build_local_details([], [], []), {})


class FormatAreaBlockTests(unittest.TestCase):
    def test_includes_area_name_and_feature(self):
        block = format_area_block(["수도권", [["서울"], ["950만명"]], "중심지"])
        self.assertIn("수도권 정보:", block)
        self.assertIn("- 서울: 950만명", block)
        self.assertIn("- 특징: 중심지", block)


class FormatLocalDetailsTests(unittest.TestCase):
    def test_lists_every_city(self):
        text = format_local_details({"서울": ["남산", "한강"]})
        self.assertIn("서울:", text)
        self.assertIn("- 명소: 남산", text)
        self.assertIn("- 특징: 한강", text)


if __name__ == "__main__":
    unittest.main()
