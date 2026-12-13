import math
def calculate_spread(counts):
    if len(counts)< 2:
        raise ValueError("Нужно 2 запуска ")
    mean = sum(counts)/ len(counts)
    squared_sum = 0.0
    for count in counts:
        squared_sum += (count - mean)**2
    variance = squared_sum / (len(counts)- 1)
    std = math.sqrt(variance)
    return mean,std

def calculate_statistics(events,T):
    if T<= 0:
        raise ValueError("T должно быть положительным")
    count = len(events)
    average_rate = count/T
    return count, average_rate
def summarize_experiments(counts,T):
    if not counts or T <= 0:
        raise ValueError("Нужен не пустой список и положительные T")
    mean_count = sum(counts)/len(counts)
    mean_rate = mean_count/T
    min_count = min(counts)
    max_count = max(counts)

    return mean_count, mean_rate, min_count , max_count

def calculate_fano(counts):
    mean,std = calculate_spread(counts)
    if mean == 0:
        raise ValueError("Среднее должно быть больше 0 ")
    variance = std**2
    fano = variance/mean
    return fano
import random
from statistics import quantiles


def bootstrap_fano(counts, n_resamples=1000, seed=42):
    if len(counts) < 2:
        raise ValueError("Недостаточно наблюдений")
    if n_resamples < 2:
        raise ValueError("Недостаточно повторных выборок")
    rng = random.Random(seed)
    estimates = []
    for _ in range(n_resamples):
        sample = rng.choices(
            counts,
            k=len(counts)
        )
        if sum(sample) == 0:
            raise ValueError(
                "Невозможно рассчитать Фано: среднее равно 0"
            )
        fano = calculate_fano(sample)
        estimates.append(fano)
    bounds = quantiles(
        estimates,
        n=1000,
        method="inclusive"
    )
    lower = bounds[24]
    upper = bounds[974]
    return lower, upper