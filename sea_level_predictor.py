import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    plt.figure(figsize=(10,6))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    slope, intercept, r, p, std_err = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )
    # Create a range of years for the line
    first_range_of_years = range(df["Year"].min(), 2051)   
    
    # Plot 
    plt.plot(
        first_range_of_years,
        intercept + slope * first_range_of_years, color="red"
    )


    # Second df with lastest years (>=2000)
    lastest_years = df[df["Year"] >= 2000]
    # Create second line of best fit
    slope2, intercept2, r2, p2, std_err2 = linregress(
        lastest_years["Year"],
        lastest_years["CSIRO Adjusted Sea Level"]
    )
    # Create a range of years for the line
    range_of_years = range(2000,2051)
    
    # Plot    
    plt.plot(
        range_of_years,
        intercept2 + slope2 * range_of_years, color="green")
    
    
    # Add labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()