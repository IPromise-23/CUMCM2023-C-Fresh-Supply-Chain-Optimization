import unittest

from fresh_supply_chain.category_pricing import DEFAULT_CATEGORIES, optimize_category_prices


class CategoryPricingTest(unittest.TestCase):
    def test_optimization_is_deterministic_for_same_seed(self):
        first = optimize_category_prices(seed=2023, restarts=5)
        second = optimize_category_prices(seed=2023, restarts=5)

        self.assertEqual(first, second)

    def test_prices_stay_inside_category_bounds(self):
        result = optimize_category_prices(seed=7, restarts=5)

        for category, price in zip(DEFAULT_CATEGORIES, result.prices):
            self.assertGreaterEqual(price, category.min_price)
            self.assertLessEqual(price, category.max_price)

    def test_profit_components_match_total_profit(self):
        result = optimize_category_prices(seed=11, restarts=5)

        self.assertAlmostEqual(sum(result.category_profits), result.profit)


if __name__ == "__main__":
    unittest.main()
