# Amarnath Pohanerkar
# Date - 11-28-2026
# Plots total population over the years for several countries.

# importing required libraries.
import pandas as pd
import matplotlib.pyplot as plt


# The csv file to read dataset for population.
CSV_FILE = "C:/Users/amarp/OneDrive/Documents/Python and Data Analytics/W12 Assignment/API_SP.POP.TOTL_DS2_en_csv_v2_58181.csv"
COUNTRIES = ["United States", "China", "India", "Brazil"]


# Function to load the World Bank CSV.
def load_population_data(path):
    df = pd.read_csv(path, encoding="utf-8-sig")
    # Keep only the country name and the year columns.
    year_cols = [c for c in df.columns if c.isdigit()]
    df = df[["Country Name"] + year_cols].set_index("Country Name")
    df.columns = df.columns.astype(int)
    return df

# Function to Draw one line per country showing population (in millions) by year.
def plot_population_growth(df, countries):

    fig, ax = plt.subplots(figsize=(10, 6))

    for country in countries:
        if country not in df.index:
            print(f"Warning: '{country}' not found in dataset - skipping.")
            continue
        series = df.loc[country].dropna() / 1_000_000  # convert to millions
        ax.plot(series.index, series.values, linewidth=2, label=country)

    ax.set_title("Population Growth by Country, 1960-2025", fontsize=14)
    ax.set_xlabel("Year")
    ax.set_ylabel("Population (millions)")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend(title="Country")

    fig.tight_layout()
    return fig

# Function to Print a short numeric comparison to back up the visual trends.
def print_growth_summary(df, countries):
    first_year, last_year = df.columns.min(), df.columns.max()
    print(f"\nPopulation change {first_year} -> {last_year}")
    print(f"{'Country':<16}{'Start (M)':>12}{'End (M)':>12}{'Growth':>10}")
    for country in countries:
        if country not in df.index:
            continue
        start = df.loc[country, first_year] / 1_000_000
        end = df.loc[country, last_year] / 1_000_000
        pct = (end / start - 1) * 100
        print(f"{country:<16}{start:>12.1f}{end:>12.1f}{pct:>9.0f}%")


# Reading the dataset file.
df = load_population_data(CSV_FILE)
# Printing growth Summary.
print_growth_summary(df, COUNTRIES)
# Plot to visualize population.
fig = plot_population_growth(df, COUNTRIES)
fig.savefig("population_growth.png", dpi=150)
plt.show()


