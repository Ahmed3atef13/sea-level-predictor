# Sea Level Predictor

This project is for the Data Analysis with Python self-study package.

The project analyzes global average sea level change from 1880 to 2014. It uses Python to create a scatter plot and two regression lines to predict sea level rise until 2050.

## Tools Used

Python  
Pandas  
Matplotlib  
SciPy  

## What the project does

The project reads the data from `epa-sea-level.csv`.

It creates a scatter plot using:
- Year as the x-axis
- CSIRO Adjusted Sea Level as the y-axis

It also creates:
- one line of best fit using all years
- one line of best fit using data from year 2000 onward

The final output is saved as:

`sea_level_plot.png`

## How to run

Install the required packages:

```bash
pip install -r requirements.txt