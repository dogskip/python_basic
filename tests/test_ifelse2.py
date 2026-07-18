import unittest

from ifesle.ifelse2 import (
    calculate_discount,
    get_file_type,
    get_season,
    validate_password,
)


class PasswordValidationTests(unittest.TestCase):
    def test_rejects_short_password(self):
        self.assertEqual(validate_password("Aa1!"), "비밀번호는 최소 8자 이상이어야 합니다.")

    def test_requires_every_character_group(self):
        self.assertEqual(
            validate_password("password1!"),
            "비밀번호는 대문자, 소문자, 숫자, 특수문자를 모두 포함해야 합니다.",
        )

    def test_accepts_valid_password(self):
        self.assertEqual(validate_password("Password1!"), "유효한 비밀번호입니다.")


class SeasonTests(unittest.TestCase):
    def test_recognizes_season_boundaries(self):
        cases = {
            (3, 20): "겨울",
            (3, 21): "봄",
            (6, 21): "여름",
            (9, 23): "가을",
            (12, 21): "겨울",
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(get_season(*value), expected)

    def test_rejects_impossible_calendar_date(self):
        self.assertEqual(get_season(2, 30), "잘못된 날짜입니다.")


class DiscountTests(unittest.TestCase):
    def test_applies_membership_then_birthday_discount(self):
        self.assertAlmostEqual(calculate_discount(1_000, "VIP", True), 720.0)

    def test_returns_full_price_without_discount(self):
        self.assertEqual(calculate_discount(1_000, "BASIC", False), 1_000)


class FileTypeTests(unittest.TestCase):
    def test_matches_extensions_case_insensitively(self):
        self.assertEqual(get_file_type("PHOTO.JPEG"), "이미지 파일")

    def test_rejects_filename_without_extension(self):
        self.assertEqual(get_file_type("README"), "잘못된 파일명입니다.")


if __name__ == "__main__":
    unittest.main()
