import unittest

import numpy as np

from feasibility_models import (
    PolynomialRidge,
    RBFRidge,
    conservative_objectives,
    incremental_pareto_mask,
    minmax_regret_index,
    pareto_mask,
    simplex_weights,
)


class FeasibilityModelTests(unittest.TestCase):
    def setUp(self):
        self.x = np.array(
            [
                [0.1, 3.0, 2.0],
                [0.2, 3.5, 4.0],
                [0.3, 4.0, 6.0],
                [0.2, 4.5, 8.0],
                [0.1, 4.0, 10.0],
            ]
        )
        self.y = 0.5 + self.x[:, 0] ** 2 + 0.02 * self.x[:, 1] - 0.01 * self.x[:, 2]

    def test_polynomial_ridge_predicts_finite_values(self):
        model = PolynomialRidge(degree=2, ridge=1e-8).fit(self.x, self.y)
        prediction = model.predict(self.x)
        self.assertEqual(prediction.shape, self.y.shape)
        self.assertTrue(np.isfinite(prediction).all())

    def test_rbf_ridge_predicts_finite_values(self):
        model = RBFRidge(gamma=1.0, ridge=1e-6).fit(self.x, self.y)
        prediction = model.predict(self.x)
        self.assertEqual(prediction.shape, self.y.shape)
        self.assertTrue(np.isfinite(prediction).all())

    def test_pareto_mask_for_minimization(self):
        objectives = np.array(
            [
                [1.0, 1.0],
                [2.0, 2.0],
                [0.8, 1.4],
                [1.4, 0.8],
            ]
        )
        self.assertEqual(pareto_mask(objectives).tolist(), [True, False, True, True])

    def test_incremental_pareto_matches_reference(self):
        rng = np.random.default_rng(42)
        objectives = rng.random((100, 3))
        self.assertEqual(
            incremental_pareto_mask(objectives).tolist(),
            pareto_mask(objectives).tolist(),
        )

    def test_conservative_objectives_penalize_odd_layer_by_validated_error(self):
        prediction = np.array([[1.0, 2.0], [1.0, 2.0]])
        baseline = np.array([[0.9, 2.1], [0.9, 2.1]])
        ranges = np.array([1.0, 2.0])
        odd = np.array([0.0, 1.0])
        layer_error = np.array([0.02, 0.03])
        adjusted, risk = conservative_objectives(
            prediction,
            baseline,
            ranges,
            odd,
            layer_error,
            disagreement_weight=0.25,
            odd_weight=2.0,
        )
        self.assertTrue(np.all(adjusted[1] > adjusted[0]))
        self.assertGreater(risk[1], risk[0])

    def test_simplex_weights_sum_to_one(self):
        weights = simplex_weights(5)
        self.assertTrue(np.allclose(weights.sum(axis=1), 1.0))
        self.assertTrue((weights >= 0).all())

    def test_minmax_regret_returns_valid_candidate(self):
        objectives = np.array(
            [
                [0.0, 1.0, 1.0],
                [1.0, 0.0, 1.0],
                [1.0, 1.0, 0.0],
                [0.5, 0.5, 0.5],
            ]
        )
        index, regrets = minmax_regret_index(objectives, simplex_weights(7))
        self.assertGreaterEqual(index, 0)
        self.assertLess(index, len(objectives))
        self.assertEqual(regrets.shape, (len(objectives),))


if __name__ == "__main__":
    unittest.main()
