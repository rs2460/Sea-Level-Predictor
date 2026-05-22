import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import linregress


def draw_plot():
    # 1. Import data
    df = pd.read_csv('epa-sea-level.csv')

    # 2. Scatter plot
    fig, ax = plt.subplots(figsize=(16, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], s=10, zorder=3)

    # 3. Line of best fit — ALL data (1880 → 2050)
    slope1, intercept1, *_ = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    x1 = np.arange(df['Year'].min(), 2051)   # 1880 … 2050  →  171 points
    y1 = slope1 * x1 + intercept1
    ax.plot(x1, y1, color='tab:red',   label='Best fit: all data')

    # 4. Line of best fit — year 2000 onwards (2000 → 2050)
    df_recent = df[df['Year'] >= 2000]
    slope2, intercept2, *_ = linregress(df_recent['Year'],
                                        df_recent['CSIRO Adjusted Sea Level'])
    x2 = np.arange(2000, 2051)               # 2000 … 2050  →  51 points
    y2 = slope2 * x2 + intercept2
    ax.plot(x2, y2, color='tab:green', label='Best fit: 2000–present')

    # 5. Labels, title, legend
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')
    ax.legend()

    plt.tight_layout()
    fig.savefig('sea_level_plot.png')
    return ax
