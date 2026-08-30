# Time Series Visualizer

A Python data visualization project that analyzes daily freeCodeCamp Forum page views from 2016 to 2019. The project uses Pandas, Matplotlib, and Seaborn to identify trends, seasonal patterns, and changes in forum traffic over time.

## Technologies Used

* Python
* Pandas
* Matplotlib
* Seaborn

## Features

* Cleans page-view data by removing extreme values
* Creates a daily page-view line chart
* Calculates average monthly page views by year
* Creates a yearly bar chart for monthly averages
* Creates year-wise box plots to identify long-term trends
* Creates month-wise box plots to identify seasonal patterns

## Project Structure

```text
time-series-visualizer/
│
├── fcc-forum-pageviews.csv
├── time_series_visualizer.py
├── main.py
├── test_module.py
├── line_plot.png
├── bar_plot.png
├── box_plot.png
└── README.md
```

## How to Run

Install the required libraries:

```bash
py -m pip install pandas matplotlib seaborn
```

Run the project:

```bash
py main.py
```

Run the tests:

```bash
py -m unittest test_module.py
```

## Visualizations

### Line Plot

Shows daily freeCodeCamp Forum page views from May 2016 through December 2019.

### Bar Plot

Shows the average daily page views for each month, grouped by year.

### Box Plots

* **Year-wise Box Plot:** Shows yearly trends in page views.
* **Month-wise Box Plot:** Shows seasonal patterns across different months.

## Dataset

The dataset contains daily page-view counts for the freeCodeCamp.org forum from **May 9, 2016 to December 3, 2019**.

## Purpose

This project demonstrates practical skills in **time-series data analysis, data cleaning, aggregation, and data visualization** using Python.

## Certification

This project was completed as part of the **FreeCodeCamp Data Analysis with Python** curriculum.
