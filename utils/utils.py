import csv
from datetime import datetime

from constants import MONTH_MAP, WEATHER_MAP
from handlers.weather_data import WeatherData
from handlers.weather_report import YearlySummary, MonthlyAverages, DailyTemperatureChart, CombineBarChart


def compute_yearly_summary(records : list[WeatherData]) -> YearlySummary:

    valid_max_temp = [row for row in records if row.max_temp is not None]
    max_temp_record = max(valid_max_temp, key = lambda row: row.max_temp)

    valid_max_hum = [row for row in records if row.max_hum is not None]
    max_hum_record = max(valid_max_hum, key=lambda row: row.max_hum)

    valid_min_temp = [row for row in records if row.min_temp is not None]
    min_temp_record = min(valid_min_temp, key = lambda row: row.min_temp)

    return YearlySummary(
        max_temp = max_temp_record.max_temp,
        max_temp_day = datetime.strptime(max_temp_record.weather_date, "%Y-%m-%d").strftime("%B %d"),

        min_temp = min_temp_record.min_temp,
        min_temp_day = datetime.strptime(min_temp_record.weather_date, "%Y-%m-%d").strftime("%B %d"),

        max_hum = max_hum_record.max_hum,
        max_hum_day = datetime.strptime(max_hum_record.weather_date, "%Y-%m-%d").strftime("%B %d"),
    )

def compute_monthly_averages(records : list[WeatherData]) -> MonthlyAverages:

    max_temp_avg = sum(row.max_temp for row in records if row.max_temp is not None) / len(records)
    min_temp_avg = sum(row.min_temp for row in records if row.min_temp is not None) / len(records)
    mean_hum_avg = sum(row.mean_hum for row in records if row.max_hum is not None) / len(records)

    return MonthlyAverages(
        max_temp_avg=int(max_temp_avg),
        min_temp_avg=int(min_temp_avg),
        mean_hum_avg=int(mean_hum_avg),
    )

def create_temperature_chart(records : list[WeatherData]) -> DailyTemperatureChart:

    max_temp = [row.max_temp for row in records if row.max_temp is not None]
    min_temp = [row.min_temp for row in records if row.min_temp is not None]

    temp_day = [datetime.strptime(row.weather_date, "%Y-%m-%d").strftime("%d") for row in records if row.weather_date is not None]

    month = datetime.strptime(records[0].weather_date, "%Y-%m-%d").strftime("%B")
    year = datetime.strptime(records[0].weather_date, "%Y-%m-%d").strftime("%Y")

    return DailyTemperatureChart(
        max_temp = max_temp,
        min_temp = min_temp,

        temp_day = temp_day,
        year = year,
        month = month
    )

def create_combine_chart(records : list[WeatherData]) -> CombineBarChart:

    max_temp = [row.max_temp for row in records if row.max_temp is not None]
    min_temp = [row.min_temp for row in records if row.min_temp is not None]

    temp_day = [datetime.strptime(row.weather_date, "%Y-%m-%d").strftime("%d") for row in records if row.weather_date is not None]

    month = datetime.strptime(records[0].weather_date, "%Y-%m-%d").strftime("%B")
    year = datetime.strptime(records[0].weather_date, "%Y-%m-%d").strftime("%Y")

    return CombineBarChart(
        max_temp = max_temp,
        min_temp = min_temp,

        temp_day = temp_day,
        year = year,
        month = month
    )

def display_yearly_summary(results : YearlySummary):
    print(YearlySummary.get_max_temp(results))
    print(YearlySummary.get_min_temp(results))
    print(YearlySummary.get_max_hum(results))
    print("\n")

def display_monthly_averages(results : MonthlyAverages):
    print(MonthlyAverages.get_max_avg(results))
    print(MonthlyAverages.get_min_avg(results))
    print(MonthlyAverages.get_mean_avg(results))
    print("\n")

def display_daily_temperature_chart(results : DailyTemperatureChart):
    DailyTemperatureChart.get_temp_chart(results)
    print("\n")

def display_combine_bar_chart(results : CombineBarChart):
    CombineBarChart.get_combine_bar_chart(results)
    print("\n")

def read_single_file(data, file):

    with open(file.path, encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            if row[WEATHER_MAP["max_temp"]] == "" and row[WEATHER_MAP["min_temp"]] == "" and row[WEATHER_MAP["mean_hum"]] == "" and row[WEATHER_MAP["max_hum"]] == "" :
                continue

            record = WeatherData(
                weather_date=row[WEATHER_MAP["weather_date"]],
                max_temp=int(row[WEATHER_MAP["max_temp"]]) if row[WEATHER_MAP["max_temp"]] != "" else None,

                min_temp=int(row[WEATHER_MAP["min_temp"]]) if row[WEATHER_MAP["min_temp"]] != "" else None,
                max_hum=int(row[WEATHER_MAP["max_hum"]]) if row[WEATHER_MAP["max_hum"]] != "" else None,
                mean_hum=int(row[WEATHER_MAP["mean_hum"]]) if row[WEATHER_MAP["mean_hum"]] != "" else None,
            )
            data.append(record)

    return data

def read_year_month(arg_list):
    data, folder, year, month = arg_list
    flag = False
    data = []

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and year in file.name and MONTH_MAP[month] in file.name:
            data = read_single_file(data, file)
            flag = True
            break

    if not flag:
        return []

    return data

def read_year(arg_list):
    data, folder, year, month = arg_list
    data = []

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and month is None and year in file.name:
            data = read_single_file(data, file)

    return data
