import unittest
from pathlib import Path

from localbuka import build_reply, extract_preferences, load_menu


PROJECT_FOLDER = Path(__file__).resolve().parents[1]


class AssistantTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.menu = load_menu(PROJECT_FOLDER / "data" / "menu_items.json")

    def test_food_request_is_changed_to_preferences(self):
        preferences, notes = extract_preferences(
            "I want cheap spicy Nigerian food in Yaba", self.menu
        )
        self.assertEqual(preferences["max_price_ngn"], 5_000)
        self.assertEqual(preferences["spice_level"], 4)
        self.assertEqual(preferences["area"], "yaba")
        self.assertIn("nigerian", preferences["cuisines"])
        self.assertIn("budget", notes["understood"])

    def test_no_pepper_is_treated_as_mild(self):
        preferences, _ = extract_preferences(
            "I want Nigerian food with no pepper", self.menu
        )
        self.assertEqual(preferences["spice_level"], 1)

    def test_near_me_request_asks_for_an_area(self):
        reply = build_reply("I want cheap food near me", self.menu)
        self.assertIn("cannot see your live location", reply)

    def test_allergy_request_includes_a_warning(self):
        reply = build_reply("I have a peanut allergy", self.menu)
        self.assertIn("verified allergen details", reply)

    def test_impossible_budget_returns_a_clear_message(self):
        reply = build_reply("I want vegan food under ₦500", self.menu)
        self.assertIn("could not find a dish", reply)
        self.assertIn("will not ignore a dietary requirement", reply)


if __name__ == "__main__":
    unittest.main()
