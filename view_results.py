from pathlib import Path

from storage import load_results
from analysis import calculate_spread
from plots import plot_comparison


def main():
    results_path = Path(__file__).parent / "results.csv"

    poisson_counts, hawkes_counts = load_results(results_path)

    poisson_mean, poisson_std = calculate_spread(poisson_counts)
    hawkes_mean, hawkes_std = calculate_spread(hawkes_counts)

    print(
        f"Пуассон: среднее = {poisson_mean:.2f}, "
        f"разброс = {poisson_std:.2f}"
    )
    print(
        f"Хоукс: среднее = {hawkes_mean:.2f}, "
        f"разброс = {hawkes_std:.2f}"
    )

    plot_comparison(poisson_counts, hawkes_counts)


if __name__ == "__main__":
    main()