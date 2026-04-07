# Statistical Engine

## Project Overview
This project implements a statistical engine that computes mean, median, and variance from datasets. It also includes a Monte Carlo simulation to generate salary data.

## Mathematical Logic
- Mean: sum(data) / n
- Median:
  - Odd: middle value
  - Even: average of two middle values
- Variance:
  - Sample variance uses (n-1)
  - Population variance uses n

## Setup Instructions
1. Clone the repository
2. Run:
   python main.py

## Testing
Run:
python -m unittest tests/test_stat_engine.py

## Acceptance Criteria Checklist
- Handles empty list ✔
- Correct mean ✔
- Correct median (odd/even) ✔
- Correct variance ✔