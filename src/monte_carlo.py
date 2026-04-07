import random

def simulate_salaries(n=50):
    return [random.randint(30000, 300000) for _ in range(n)]