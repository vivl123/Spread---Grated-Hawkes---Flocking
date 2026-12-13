import matplotlib.pyplot as plt
from hawkes import simulate_hawkes, calculate_intensity_curve
def plot_comparison(poisson_counts,hawkes_counts):
    all_counts  = poisson_counts + hawkes_counts
    bins  = range(min(all_counts),max(all_counts)+6,5)
    plt.figure(figsize=(10,4))
    plt.hist(poisson_counts,bins = bins,alpha =0.6, label = "Пуассон",edgecolor = "black"
             )
    plt.hist(hawkes_counts, bins = bins,alpha =0.6, label = "Хоукс",edgecolor = "black")
    plt.xlabel("Количество событий за запуск")
    plt.ylabel("Количество запусков")
    plt.title("Сравнение Пуассона и Хоукса")
    plt.legend()
    plt.grid(axis = "y")
    plt.show()
def plot_count(counts):
    plt.figure(figsize=(10,4))
    plt.hist(counts,bins = 15 , edgecolor = "black")
    plt.xlabel("Количество событий за запуск")
    plt.ylabel("")
    plt.title("")
    plt.grid(axis = "y")

    plt.show()
def plot_event(events,T):
    plt.figure(figsize=(10,3))
    plt.eventplot(events)
    plt.xlim(0,T)
    plt.yticks([])
    plt.xlabel("Время")
    plt.title("Мoменты событий")
    plt.grid(axis = "x")

    plt.show()
def plot_hawkes_run(mu,alpha, beta, T):
    events = simulate_hawkes(mu,alpha, beta, T)
    times,intensities  = calculate_intensity_curve(mu, events, alpha, beta, T)
    fig ,axes = plt.subplots(2,1,
                             figsize=(10, 6),
                             sharex=True,
                             gridspec_kw={"height_ratios": [3, 1]}
                             )
    axes[0].plot(times, intensities)
    axes[0].set_ylabel("Интенсивность")
    axes[0].set_title("Один запуск процесса Хоукса")
    axes[0].grid()

    axes[1].eventplot(events)
    axes[1].set_xlabel("Время")
    axes[1].set_ylabel("События")
    axes[1].set_yticks([])
    axes[1].set_xlim(0, T)

    plt.tight_layout()
    plt.show()

def plot_stability(results):
    eta = [r["eta"] for r in results]
    fano_exp = [r["fano_exp"] for r in results]
    fano_theory = [r["fano_theory"] for r in results]
    plt.figure(figsize=(10, 6))
    plt.plot(eta,fano_exp,marker="o",label="Experimental Fano")
    plt.plot(eta,fano_theory,marker="s",linestyle="--",label="Asymptotic theoretical Fano")

    plt.xlabel("Branching ratio")
    plt.ylabel("Fano factor")
    plt.title("Hawkes process stability")

    plt.yscale("log")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    fano_finite = [
        r["fano_finite"] for r in results
    ]

    plt.plot(
    eta,
    fano_finite,
    marker="^",
    linestyle=":",
    label="Finite-time theoretical Fano"
    )
    lower = [r["lower"] for r in results]
    upper = [r["upper"] for r in results]

    plt.fill_between(
    eta,
    lower,
    upper,
    alpha=0.2,
    color="blue",
    label="95% Bootstrap CI"
)
    plt.legend()
    plt.show()
def plot_convergence(results):

    T = [r["T"] for r in results]

    fano_exp = [r["fano_exp"] for r in results]
    fano_theory = [r["fano_theory"] for r in results]
    fano_finite = [r["fano_finite"] for r in results]

    lower = [r["lower"] for r in results]
    upper = [r["upper"] for r in results]

    plt.figure(figsize=(10, 6))

    plt.plot(
        T, fano_exp,
        marker="o",
        label="Experimental Fano"
    )

    plt.plot(
        T, fano_theory,
        linestyle="--",
        label="Asymptotic theoretical Fano"
    )

    plt.plot(
        T, fano_finite,
        marker="^",
        linestyle=":",
        label="Finite-time theoretical Fano"
    )

    # Доверительный интервал
    plt.fill_between(
        T,
        lower,
        upper,
        alpha=0.2,
        color="blue",
        label="95% Bootstrap CI"
    )

    plt.xlabel("Observation time T")
    plt.ylabel("Fano factor")
    plt.title("Hawkes process convergence")

    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()
def plot_benchmark(results):

    T = [r["T"] for r in results]

    slow = [r["slow_time"] for r in results]
    fast = [r["fast_time"] for r in results]
    speedup = [r["speedup"] for r in results]

    plt.figure(figsize=(10, 6))

    plt.plot(T, slow, marker="o", label="Old algorithm")
    plt.plot(T, fast, marker="s", label="New algorithm")

    plt.xlabel("Simulation time T")
    plt.ylabel("Execution time (seconds)")
    plt.title("Algorithm performance")

    plt.yscale("log")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.figure(figsize=(10, 6))

    plt.plot(T, speedup, marker="o")

    plt.xlabel("Simulation time T")
    plt.ylabel("Speedup")
    plt.title("Hawkes algorithm optimization")

    plt.grid(True)
    plt.tight_layout()
    plt.show()
def plot_intensity(times,intensities):
    plt.figure(figsize=(10,4))
    plt.plot(times,intensities)
    plt.xlabel("Время")
    plt.ylabel("Интенсивность")
    plt.title("Интесивность процесса Хоукса ")
    plt.grid()

    plt.show()

