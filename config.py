


mu = 0.2
alpha = 0.6
beta = 1.0
T = 100.0
runs = 100
seed = 42

# Параметры исследования устойчивости
#####################################################
eta_values = [0.8, 0.9, 0.95]

stability_beta = 1.0
target_rate = 2.0
stability_T = 200
stability_runs = 1000

# Исследование сходимости

convergence_eta = 0.95
convergence_beta = 1.0
convergence_rate = 2.0
convergence_T_values = [50, 100,200,500,1000]
convergence_runs = 1000
# Исследование производительности

benchmark_mu = 0.1
benchmark_alpha = 0.95
benchmark_beta = 1.0

benchmark_T_values = [50, 100, 200, 500, 1000]

benchmark_runs = 20