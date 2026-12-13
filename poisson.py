import math
from math import factorial
import random
def puasson(t,k):
    if k>=0:
        X =t ** k/factorial(k) *  math.exp(-t)
        return X

def simulate_poisson(rate,T):
    if rate <= 0 or T<= 0:
        raise ValueError("rate и  T должны быть положительными ")
    t = 0.0
    events = []
    while True:
        wait = random.expovariate(rate)
        t  += wait
        if t>T:
            break
        else:
            events.append(t)
    return events