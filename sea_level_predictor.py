import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    df = pd.read_csv("epa-sea-level.csv")
    df = df[["Year", "CSIRO Adjusted Sea Level"]].dropna()

    fig, ax = plt.subplots()

    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    result = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years = list(range(1880, 2051))
    sea_levels = [result.intercept + result.slope * year for year in years]
    ax.plot(years, sea_levels, color="red")

    df_recent = df[df["Year"] >= 2000]
    result_recent = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])
    years_recent = list(range(2000, 2051))
    sea_levels_recent = [result_recent.intercept + result_recent.slope * year for year in years_recent]
    ax.plot(years_recent, sea_levels_recent, color="green")

    ax.set_xlim(1880, 2050)

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    plt.savefig("sea_level_plot.png")

    return plt