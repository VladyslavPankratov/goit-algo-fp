import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate

n_trials = 1_000_000
rolls = np.random.randint(1, 7, size=(n_trials, 2))
sums = rolls.sum(axis=1)

counts = np.bincount(sums, minlength=13)[2:]
prob_mc = counts / n_trials

comb_counts = np.array([1,2,3,4,5,6,5,4,3,2,1])
prob_analytical = comb_counts / 36

df = pd.DataFrame({
    'Sum': np.arange(2,13),
    'Monte Carlo Probability': prob_mc,
    'Analytical Probability': prob_analytical,
    'Frequency': counts
})

# Console table
print(tabulate(df, headers='keys', tablefmt='psql', showindex=False))

# And your plot as before
plt.bar(df['Sum'] - 0.2, df['Monte Carlo Probability'], width=0.4, label='Monte Carlo')
plt.bar(df['Sum'] + 0.2, df['Analytical Probability'], width=0.4, label='Analytical')
plt.xticks(df['Sum'])
plt.xlabel('Sum of Two Dice')
plt.ylabel('Probability')
plt.title('Monte Carlo vs Analytical Probabilities')
plt.legend()
plt.tight_layout()
plt.show()

