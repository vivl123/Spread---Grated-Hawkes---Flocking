import random
from pathlib import Path

from config import (
    mu, alpha, beta, T, runs, seed,
    eta_values, stability_beta,
    target_rate, stability_T, stability_runs,
    convergence_eta, convergence_beta,
    convergence_rate, convergence_T_values,
    convergence_runs
)

from experiments import (
    run_poisson_experiments,
    run_experiments
)

from analysis import calculate_spread, calculate_fano

from plots import (
    plot_comparison,
    plot_hawkes_run,
    plot_stability,
    plot_convergence
)

from storage import save_results
from stability import run_stability_experiment
from convergence import run_convergence_experiment

from benchmark import run_benchmark
from plots import plot_benchmark

from config import (
    benchmark_mu,
    benchmark_alpha,
    benchmark_beta,
    benchmark_T_values,
    benchmark_runs
)
# 1. Базовое сравнение Хоукса и Пуассона
def run_basic_experiment():
    random.seed(seed)

    rate = mu / (1 - alpha / beta)

    poisson_counts = run_poisson_experiments(
        rate, T, runs
    )

    hawkes_counts = run_experiments(
        mu, alpha, beta, T, runs
    )

    poisson_mean, poisson_std = calculate_spread(
        poisson_counts
    )

    hawkes_mean, hawkes_std = calculate_spread(
        hawkes_counts
    )

    poisson_fano = calculate_fano(poisson_counts)
    hawkes_fano = calculate_fano(hawkes_counts)

    results_path = Path(__file__).parent / "results.csv"

    save_results(
        poisson_counts,
        hawkes_counts,
        results_path
    )

    print(f"Результаты сохранены: {results_path}")

    print(
        f"Пуассон: среднее = {poisson_mean:.2f}, "
        f"разброс = {poisson_std:.2f}"
    )

    print(
        f"Хоукс: среднее = {hawkes_mean:.2f}, "
        f"разброс = {hawkes_std:.2f}"
    )

    print(f"Коэффициент Фано Пуассона: {poisson_fano:.2f}")
    print(f"Коэффициент Фано Хоукса: {hawkes_fano:.2f}")

    plot_comparison(poisson_counts, hawkes_counts)
    plot_hawkes_run(mu, alpha, beta, T)


# 2. Исследование устойчивости
def run_stability():
    random.seed(seed)

    results = run_stability_experiment(
        eta_values,
        stability_beta,
        target_rate,
        stability_T,
        stability_runs
    )

    print("\nРезультаты исследования устойчивости:")

    for r in results:

        print("-" * 50)

        print(f"Eta: {r['eta']:.2f}")
        print(f"Mu: {r['mu']:.3f}")
        print(f"Alpha: {r['alpha']:.3f}")

        print(
            f"Средняя интенсивность: "
            f"{r['mean_rate']:.3f}"
        )

        print(
            f"Экспериментальный Фано: "
            f"{r['fano_exp']:.2f}"
        )

        print(
            f"Предельный Фано: "
            f"{r['fano_theory']:.2f}"
        )

        print(
            f"Фано при конечном T: "
            f"{r['fano_finite']:.2f}"
        )

        print(
            f"Отклонение от конечной теории: "
            f"{r['deviation']:.2f}%"
        )
        print(
            f"95% доверительный интервал: "
            f"[{r['lower']:.2f}; {r['upper']:.2f}]"
        )

        if r["theory_inside"]:
            print("Теоретическое значение входит в интервал")
        else:
            print("Теоретическое значение вне интервала")
    plot_stability(results)


# 3. Исследование сходимости
def run_convergence():
    random.seed(seed)

    results = run_convergence_experiment(
        convergence_eta,
        convergence_beta,
        convergence_rate,
        convergence_T_values,
        convergence_runs
    )

    print("\nРезультаты исследования сходимости:")

    for r in results:

        print("-" * 50)

        print(f"T: {r['T']}")
        print(f"Eta: {r['eta']:.2f}")

        print(
            f"Средняя интенсивность: "
            f"{r['mean_rate']:.3f}"
        )

        print(
            f"Экспериментальный Фано: "
            f"{r['fano_exp']:.2f}"
        )

        print(
            f"Предельный Фано: "
            f"{r['fano_theory']:.2f}"
        )

        print(
            f"Фано при конечном T: "
            f"{r['fano_finite']:.2f}"
        )

        print(
            f"Отклонение от конечной теории: "
            f"{r['deviation']:.2f}%"
        )
        print(
            f"95% доверительный интервал: "
            f"[{r['lower']:.2f}; {r['upper']:.2f}]"
        )

        if r["theory_inside"]:
            print("Теоретическое значение входит в интервал")
        else:
            print("Теоретическое значение вне интервала")

    plot_convergence(results)


def run_performance():

    results = run_benchmark(
        benchmark_mu,
        benchmark_alpha,
        benchmark_beta,
        benchmark_T_values,
        benchmark_runs
    )

    for r in results:

        print("-" * 50)

        print(f"T: {r['T']}")
        print(f"Старый алгоритм: {r['slow_time']:.6f} с")
        print(f"Новый алгоритм: {r['fast_time']:.6f} с")
        print(f"Ускорение: {r['speedup']:.2f} раза")

    plot_benchmark(results)
def main():

    while True:

        print("\nВыберите эксперимент:")
        print("1. Сравнение Хоукса и Пуассона")
        print("2. Исследование устойчивости")
        print("3. Исследование сходимости")
        print("4. Исследование производительности")
        print("0. Выход")

        choice = input("Введите номер: ").strip()

        if choice == "1":
            run_basic_experiment()

        elif choice == "2":
            run_stability()

        elif choice == "3":
            run_convergence()
        elif choice == "4":
            run_performance()
        elif choice == "0":
            break

        else:
            print("Некорректный выбор")


if __name__ == "__main__":
    main()