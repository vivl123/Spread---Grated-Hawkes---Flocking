import random
import math

from hawkes import simulate_hawkes
from hawkes import simulate_hawkes_slow


def test_hawkes_optimization():

    mu = 0.1
    alpha = 0.95
    beta = 1.0
    T = 300

    random.seed(42)
    old_events = simulate_hawkes_slow(
        mu, alpha, beta, T
    )

    random.seed(42)
    new_events = simulate_hawkes(
        mu, alpha, beta, T
    )

    assert len(old_events) == len(new_events)

    for old, new in zip(old_events, new_events):

        assert math.isclose(
            old,
            new,
            rel_tol=1e-10,
            abs_tol=1e-10
        )

    print("Тест оптимизации пройден успешно")


if __name__ == "__main__":
    test_hawkes_optimization()