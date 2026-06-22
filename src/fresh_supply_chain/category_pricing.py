"""Category-level pricing and replenishment optimization.

This module is a cleaned-up, deterministic version of the simulated annealing
model used in the original second-question script.
"""

from __future__ import annotations

import argparse
import math
import random
from dataclasses import dataclass
from typing import Callable, Iterable, Sequence


DemandCurve = Callable[[float], float]


@dataclass(frozen=True)
class CategoryModel:
    """One vegetable category in the pricing model."""

    name: str
    wholesale_cost: float
    min_price: float
    max_price: float
    demand_curve: DemandCurve

    def demand(self, price: float) -> float:
        return max(0.0, self.demand_curve(price))

    def profit(self, price: float) -> float:
        quantity = self.demand(price)
        return quantity * (price - self.wholesale_cost)


@dataclass(frozen=True)
class OptimizationResult:
    prices: tuple[float, ...]
    profit: float
    category_profits: tuple[float, ...]
    predicted_quantities: tuple[float, ...]


DEFAULT_CATEGORIES: tuple[CategoryModel, ...] = (
    CategoryModel(
        name="cauliflower",
        wholesale_cost=8.841669078,
        min_price=8.7396,
        max_price=20.0,
        demand_curve=lambda x: -4.131 * x**3 + 112.35 * x**2 - 1020.3 * x + 3131.8,
    ),
    CategoryModel(
        name="leafy",
        wholesale_cost=3.58,
        min_price=3.57,
        max_price=8.0,
        demand_curve=lambda x: -34.708 * x**2 + 401.27 * x - 994.66,
    ),
    CategoryModel(
        name="chili",
        wholesale_cost=4.193145391,
        min_price=4.0997,
        max_price=20.0,
        demand_curve=lambda x: -0.563 * x**3 + 14.549 * x**2 - 118.36 * x + 342.08,
    ),
    CategoryModel(
        name="eggplant",
        wholesale_cost=4.986751587,
        min_price=5.0548,
        max_price=20.0,
        demand_curve=lambda x: -2.0816 * x**4
        + 45.503 * x**3
        - 364.95 * x**2
        + 1277.7 * x
        - 1631.5,
    ),
    CategoryModel(
        name="mushroom",
        wholesale_cost=3.92792886,
        min_price=4.21,
        max_price=10.0,
        demand_curve=lambda x: 1.0609 * x**2 - 21.054 * x + 137.31,
    ),
    CategoryModel(
        name="aquatic_root",
        wholesale_cost=15.59681515,
        min_price=16.19,
        max_price=20.0,
        demand_curve=lambda x: 0.1559 * x**2 - 6.3401 * x + 79.703,
    ),
)


def total_profit(categories: Sequence[CategoryModel], prices: Sequence[float]) -> float:
    return sum(category.profit(price) for category, price in zip(categories, prices))


def _clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(upper, value))


def _initial_solution(categories: Sequence[CategoryModel], rng: random.Random) -> list[float]:
    return [rng.uniform(category.min_price, category.max_price) for category in categories]


def _neighbor(
    categories: Sequence[CategoryModel],
    prices: Sequence[float],
    rng: random.Random,
    step_size: float,
) -> list[float]:
    return [
        _clamp(price + rng.uniform(-step_size, step_size), category.min_price, category.max_price)
        for category, price in zip(categories, prices)
    ]


def optimize_category_prices(
    categories: Sequence[CategoryModel] = DEFAULT_CATEGORIES,
    *,
    seed: int = 2023,
    restarts: int = 200,
    initial_temperature: float = 1000.0,
    cooling_rate: float = 0.95,
    stop_temperature: float = 0.01,
    step_size: float = 0.1,
) -> OptimizationResult:
    """Optimize category prices with simulated annealing.

    The objective maximizes total category profit:
        predicted_quantity(price) * (price - wholesale_cost)
    """

    if not categories:
        raise ValueError("categories must not be empty")
    if not 0 < cooling_rate < 1:
        raise ValueError("cooling_rate must be between 0 and 1")
    if restarts <= 0:
        raise ValueError("restarts must be positive")

    rng = random.Random(seed)
    best_prices: list[float] | None = None
    best_profit = -math.inf

    for _ in range(restarts):
        current_prices = _initial_solution(categories, rng)
        current_profit = total_profit(categories, current_prices)
        temperature = initial_temperature

        while temperature > stop_temperature:
            candidate_prices = _neighbor(categories, current_prices, rng, step_size)
            candidate_profit = total_profit(categories, candidate_prices)
            improvement = candidate_profit - current_profit

            if improvement > 0 or rng.random() < math.exp(improvement / temperature):
                current_prices = candidate_prices
                current_profit = candidate_profit

                if current_profit > best_profit:
                    best_prices = current_prices.copy()
                    best_profit = current_profit

            temperature *= cooling_rate

    if best_prices is None:
        raise RuntimeError("optimization did not produce a solution")

    category_profits = tuple(
        category.profit(price) for category, price in zip(categories, best_prices)
    )
    predicted_quantities = tuple(
        category.demand(price) for category, price in zip(categories, best_prices)
    )

    return OptimizationResult(
        prices=tuple(best_prices),
        profit=best_profit,
        category_profits=category_profits,
        predicted_quantities=predicted_quantities,
    )


def format_result(
    result: OptimizationResult,
    categories: Iterable[CategoryModel] = DEFAULT_CATEGORIES,
) -> str:
    lines = ["category,price,predicted_quantity,profit"]
    for category, price, quantity, profit in zip(
        categories,
        result.prices,
        result.predicted_quantities,
        result.category_profits,
    ):
        lines.append(f"{category.name},{price:.4f},{quantity:.4f},{profit:.4f}")
    lines.append(f"total,,,{result.profit:.4f}")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2023)
    parser.add_argument("--iterations", type=int, default=200, help="Number of restarts.")
    parser.add_argument("--step-size", type=float, default=0.1)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result = optimize_category_prices(
        seed=args.seed,
        restarts=args.iterations,
        step_size=args.step_size,
    )
    print(format_result(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

