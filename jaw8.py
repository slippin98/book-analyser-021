dates = [
    '2023-01-01', '2023-01-04', '2023-01-08', '2023-01-09', '2023-01-24',
    '2023-02-02', '2023-02-03', '2023-02-14', '2023-02-18', '2023-02-19',
    '2023-03-01', '2023-03-07', '2023-03-18', '2023-03-21', '2023-03-23',
    '2023-04-01', '2023-04-09', '2023-04-25', '2023-04-26', '2023-04-28',
    '2023-05-07', '2023-05-25', '2023-05-31',
    '2023-06-04', '2023-06-12', '2023-06-20', '2023-06-28',
    '2023-07-03', '2023-07-04', '2023-07-13', '2023-07-18', '2023-07-30',
    '2023-08-02', '2023-08-03', '2023-08-23',
    '2023-09-03', '2023-09-04', '2023-09-08', '2023-09-28',
    '2023-10-06', '2023-10-07', '2023-10-12', '2023-10-22',
    '2023-11-06', '2023-11-20', '2023-11-21',
    '2023-12-09', '2023-12-13', '2023-12-15'
]

ml_rain = [
    8, 5, 24, 4, 22,
    1, 3, 7, 8, 17,
    23, 18, 14, 8, 15,
    6, 23, 14, 11, 9,
    11, 4, 3,
    9, 2, 24, 15,
    10, 21, 20, 12, 19,
    22, 8, 25,
    13, 9, 15, 21,
    9, 23, 22, 21,
    18, 24, 8,
    21, 23, 18
]

from collections import defaultdict
from datetime import datetime

##datetime: A built-in Python tool that understands dates so we can easily turn "2023-01-12" into "Jan 23".
##defaultdict(int): A special dictionary that automatically starts any new month at 0 so we can add numbers to it without getting an error.


def process_rain(ml_rain, dates):
  months = {
      "01": "Jan",
      "02": "Feb",
      "03": "Mar",
      "04": "Apr",
      "05": "May",
      "06": "Jun",
      "07": "Jul",
      "08": "Aug",
      "09": "Sep",
      "10": "Oct",
      "11": "Nov",
      "12": "Dec",
  }

  totals = {}

  for rain, date in zip(ml_rain, dates):
    year = date[2:4]
    month_num = date[5:7]
    label = f"{months[month_num]} {year}"

    if label not in totals:
      totals[label] = 0
    totals[label] += rain

  return list(totals.items())


result = process_rain(ml_rain, dates)
print(result)

import matplotlib.pyplot as plt

def visualise_rain(months_rain):
    # generates a bar chart with the months on the x axis, amount rain in y axis.
      # Separate the list of tuples into two lists for X and Y axes
  months = [item[0] for item in months_rain]
  rain_totals = [item[1] for item in months_rain]

  # Create the bar chart
  plt.figure(figsize=(10, 5))
  plt.bar(months, rain_totals, color="skyblue", edgecolor="navy")

  # Add labels and title
  plt.xlabel("Month")
  plt.ylabel("Rainfall (ml)")
  plt.title("Monthly Rainfall Totals (2023)")
  plt.xticks(rotation=45)
  plt.tight_layout()

  # Display the chart
  plt.show()

visualise_rain(result)

  