from itertools import combinations_with_replacement

import numpy as np


def _as_2d(values):
    array = np.asarray(values, dtype=float)
    if array.ndim != 2:
        raise ValueError("Expected a two-dimensional array.")
    return array


class _Scaler:
    def fit(self, x):
        x = _as_2d(x)
        self.mean_ = x.mean(axis=0)
        self.scale_ = x.std(axis=0)
        self.scale_[self.scale_ == 0] = 1.0
        return self

    def transform(self, x):
        return (_as_2d(x) - self.mean_) / self.scale_


def _polynomial_matrix(x, degree):
    x = _as_2d(x)
    columns = [np.ones(len(x))]
    for current_degree in range(1, degree + 1):
        for indices in combinations_with_replacement(range(x.shape[1]), current_degree):
            columns.append(np.prod(x[:, indices], axis=1))
    return np.column_stack(columns)


class PolynomialRidge:
    def __init__(self, degree=2, ridge=1e-8):
        self.degree = degree
        self.ridge = ridge

    def fit(self, x, y):
        self.scaler_ = _Scaler().fit(x)
        matrix = _polynomial_matrix(self.scaler_.transform(x), self.degree)
        penalty = np.eye(matrix.shape[1]) * self.ridge
        penalty[0, 0] = 0.0
        self.coef_ = np.linalg.solve(matrix.T @ matrix + penalty, matrix.T @ np.asarray(y, dtype=float))
        return self

    def predict(self, x):
        matrix = _polynomial_matrix(self.scaler_.transform(x), self.degree)
        return matrix @ self.coef_


class RBFRidge:
    def __init__(self, gamma=1.0, ridge=1e-6):
        self.gamma = gamma
        self.ridge = ridge

    def _kernel(self, x, centers):
        distance_sq = ((x[:, None, :] - centers[None, :, :]) ** 2).sum(axis=2)
        return np.exp(-self.gamma * distance_sq)

    def fit(self, x, y):
        self.scaler_ = _Scaler().fit(x)
        self.centers_ = self.scaler_.transform(x)
        kernel = self._kernel(self.centers_, self.centers_)
        self.weights_ = np.linalg.solve(
            kernel + self.ridge * np.eye(len(kernel)),
            np.asarray(y, dtype=float),
        )
        return self

    def predict(self, x):
        transformed = self.scaler_.transform(x)
        return self._kernel(transformed, self.centers_) @ self.weights_


def pareto_mask(objectives):
    objectives = _as_2d(objectives)
    keep = np.ones(len(objectives), dtype=bool)
    for index, candidate in enumerate(objectives):
        dominated = np.all(objectives <= candidate, axis=1) & np.any(objectives < candidate, axis=1)
        dominated[index] = False
        if dominated.any():
            keep[index] = False
    return keep


def incremental_pareto_mask(objectives):
    objectives = _as_2d(objectives)
    front_indices = []
    for index, candidate in enumerate(objectives):
        if not front_indices:
            front_indices.append(index)
            continue
        front = objectives[front_indices]
        if np.any(np.all(front <= candidate, axis=1) & np.any(front < candidate, axis=1)):
            continue
        candidate_dominates = np.all(candidate <= front, axis=1) & np.any(candidate < front, axis=1)
        front_indices = [
            front_index
            for front_index, dominated in zip(front_indices, candidate_dominates)
            if not dominated
        ]
        front_indices.append(index)
    keep = np.zeros(len(objectives), dtype=bool)
    keep[front_indices] = True
    return keep


def conservative_objectives(
    prediction,
    baseline_prediction,
    ranges,
    odd_layer,
    leave_layer_nrmse,
    disagreement_weight=0.25,
    odd_weight=1.0,
):
    prediction = _as_2d(prediction)
    baseline_prediction = _as_2d(baseline_prediction)
    ranges = np.asarray(ranges, dtype=float)
    odd_layer = np.asarray(odd_layer, dtype=float)
    leave_layer_nrmse = np.asarray(leave_layer_nrmse, dtype=float)
    disagreement = np.abs(prediction - baseline_prediction) / ranges
    adjusted = (
        prediction
        + disagreement_weight * disagreement * ranges
        + odd_weight * odd_layer[:, None] * leave_layer_nrmse * ranges
    )
    risk_score = disagreement.mean(axis=1) + odd_weight * odd_layer * leave_layer_nrmse.mean()
    return adjusted, risk_score


def simplex_weights(resolution):
    if resolution < 2:
        raise ValueError("Resolution must be at least 2.")
    denominator = resolution - 1
    weights = []
    for first in range(resolution):
        for second in range(resolution - first):
            third = denominator - first - second
            weights.append([first / denominator, second / denominator, third / denominator])
    return np.asarray(weights, dtype=float)


def normalize_objectives(objectives):
    objectives = _as_2d(objectives)
    minimum = objectives.min(axis=0)
    span = objectives.max(axis=0) - minimum
    span[span == 0] = 1.0
    return (objectives - minimum) / span


def minmax_regret_index(objectives, weights):
    normalized = normalize_objectives(objectives)
    weights = _as_2d(weights)
    losses = normalized @ weights.T
    best_by_weight = losses.min(axis=0)
    regrets = (losses - best_by_weight).max(axis=1)
    return int(np.argmin(regrets)), regrets
