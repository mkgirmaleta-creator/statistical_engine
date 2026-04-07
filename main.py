from src.stat_engine import StatEngine
from src.monte_carlo import simulate_salaries

engine = StatEngine()
data = simulate_salaries()

print("Mean:", engine.mean(data))
print("Median:", engine.median(data))
print("Variance:", engine.variance(data))