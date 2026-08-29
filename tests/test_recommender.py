import unittest
from pathlib import Path

from localbuka import load_menu, recommend


PROJECT_FOLDER = Path(__file__).resolve().parents[1]


class RecommendationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.menu = load_menu(PROJECT_FOLDER / "data" / "menu_items.json")

    def test_menu_has_at_least_twenty_restaurants(self):
        restaurant_names = {item["restaurant_name"] for item in self.menu}
        self.assertGreaterEqual(len(self.menu), 20)
        self.assertGreaterEqual(len(restaurant_names), 20)

    def test_vegan_filter_does_not_return_non_vegan_food(self):
        preferences = {"dietary_tags": ["vegan"]}
        results = recommend(self.menu, preferences, limit=20)
        self.assertTrue(results)
        for result in results:
            self.assertIn("vegan", result["item"]["dietary_tags"])

    def test_results_do_not_go_above_the_budget(self):
        preferences = {"max_price_ngn": 4_500}
        results = recommend(self.menu, preferences, limit=20)
        self.assertTrue(results)
        for result in results:
            self.assertLessEqual(result["item"]["price_ngn"], 4_500)

    def test_three_users_get_different_first_results(self):
        users = [
            {
                "cuisines": ["nigerian"],
                "max_price_ngn": 5_000,
                "spice_level": 4,
                "area": "yaba",
            },
            {
                "dietary_tags": ["vegetarian"],
                "max_price_ngn": 6_500,
                "spice_level": 2,
            },
            {
                "cuisines": ["italian"],
                "max_price_ngn": 8_000,
                "spice_level": 1,
            },
        ]
        first_results = {
            recommend(self.menu, user, limit=1)[0]["item"]["id"] for user in users
        }
        self.assertEqual(len(first_results), 3)


if __name__ == "__main__":
    unittest.main()

