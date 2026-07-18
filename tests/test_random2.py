import unittest

from random.random2 import estimate_pi_error, monte_carlo_pi


class MonteCarloPiTests(unittest.TestCase):
    def test_estimate_stays_close_to_pi_with_enough_samples(self):
        estimate = monte_carlo_pi(20_000, seed=42)
        self.assertAlmostEqual(estimate, 3.1415926535, delta=0.2)

    def test_seed_makes_result_reproducible(self):
        first = monte_carlo_pi(5_000, seed=7)
        second = monte_carlo_pi(5_000, seed=7)
        self.assertEqual(first, second)

    def test_zero_samples_returns_zero(self):
        self.assertEqual(monte_carlo_pi(0, seed=1), 0.0)


class EstimatePiErrorTests(unittest.TestCase):
    def test_error_is_non_negative(self):
        self.assertGreaterEqual(estimate_pi_error(1_000, seed=42), 0.0)

    def test_more_samples_tend_to_reduce_error(self):
        small = estimate_pi_error(500, seed=42)
        large = estimate_pi_error(50_000, seed=42)
        self.assertLess(large, small + 0.5)


if __name__ == "__main__":
    unittest.main()
