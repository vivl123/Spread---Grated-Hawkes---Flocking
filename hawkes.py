import math
import random


# Прямой расчёт интенсивности
def houks(mu, t, events, alpha, beta):
    result = mu

    for events_time in events:
        if events_time < t:
            age = t - events_time
            result += alpha * math.exp(-beta * age)

    return result


# Старая реализация генератора
def simulate_hawkes_slow(mu, alpha, beta, T):

    if mu <= 0 or beta <= 0 or T <= 0:
        raise ValueError("mu, beta и T должны быть положительными")

    if alpha < 0 or alpha >= beta:
        raise ValueError("Для нашей модели 0 <= alpha < beta")

    t = 0.0
    events = []
    upper = mu

    while True:

        wait = random.expovariate(upper)
        t += wait

        if t > T:
            break

        current = houks(mu, t, events, alpha, beta)

        probability = current / upper

        if random.random() < probability:
            events.append(t)
            upper = current + alpha

        else:
            upper = current

    return events


# Оптимизированная реализация генератора
def simulate_hawkes(mu, alpha, beta, T):

    if mu <= 0 or beta <= 0 or T <= 0:
        raise ValueError("mu, beta и T должны быть положительными")

    if alpha < 0 or alpha >= beta:
        raise ValueError("Для нашей модели 0 <= alpha < beta")

    t = 0.0
    events = []
    upper = mu

    while True:

        wait = random.expovariate(upper)
        t += wait

        if t > T:
            break

        # Рекуррентный расчёт интенсивности
        current = mu + (upper - mu) * math.exp(-beta * wait)

        probability = current / upper

        if random.random() < probability:
            events.append(t)
            upper = current + alpha

        else:
            upper = current

    return events


# Построение кривой интенсивности
def calculate_intensity_curve(mu, events, alpha, beta, T):

    times = []
    intensities = []

    for i in range(1001):
        t = T * i / 1000

        value = houks(mu, t, events, alpha, beta)

        times.append(t)
        intensities.append(value)

    return times, intensities