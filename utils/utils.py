from datetime import datetime

from handlers.read_files import FileReader
from constants import MONTH_MAP


def calculate_avg_highest_temperature(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = "Max TemperatureC"
    max_avg = get_weather_average(data, attribute)

    return f"Highest Average : {max_avg}C"

def calculate_avg_lowest_temperature(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = "Min TemperatureC"
    min_avg = get_weather_average(data, attribute)

    return f"Lowest Average : {min_avg}C"

def calculate_avg_mean_humidity(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = " Mean Humidity"
    mean_avg = get_weather_average(data, attribute)

    return f"Average Mean Humidity: {mean_avg}%"

def get_weather_average(data, attribute):
    total_temp = 0
    total_days = 0

    for row in data:
        if row[attribute] == "":
            continue
        else:
            total_temp += int(row[attribute])
            total_days += 1

    average = int(total_temp / total_days)

    return average

def calculate_max_temperature(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = "Max TemperatureC"
    max_temp, temp_day = get_weather_extremes(data, attribute)

    return f"Highest: {max_temp}C on {temp_day}"

def calculate_min_temperature(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = "Min TemperatureC"
    min_temp, temp_day = get_weather_extremes(data, attribute)

    return f"Lowest: {min_temp}C on {temp_day}"

def calculate_max_humidity(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    attribute = "Max Humidity"
    max_hum, hum_day = get_weather_extremes(data, attribute)

    return f"Humidity: {max_hum}% on {hum_day}"

def get_weather_extremes(data, attribute):
    day_format = "%Y-%m-%d"
    day = None
    temp = None

    compare = max if "Max" in attribute else min
    for row in data:
        if row[attribute] == "":
            continue
        value = int(row[attribute])
        if temp is None or compare(temp, value) != temp:
            temp = value
            day = datetime.strptime(row["PKT"], day_format)

    temp_day = day.strftime("%B %d")

    return temp, temp_day

def read_single_file(data, file):
    with open(file.path, encoding="utf-8") as file:
        header = file.readline().strip().split(",")

        for line in file:
            values = line.split(",")
            row = {}

            for key, value in enumerate(header):
                if key < len(values):
                    row[value] = values[key]
            data.append(row)

    return data

def make_year_report(arg_list):
    file_path, years, month = arg_list

    for year in years:
        # importing WeatherReport class here due to circular import issues
        from handlers.weather_report import WeatherReport
        arg_list = [file_path, year, month]

        report = WeatherReport(arg_list)
        report.display_yearly_report()
        report.generate_yearly_report(year, "report.txt")

def make_month_report(arg_list):
    file_path, arguments = arg_list
    for arg in arguments:

        if "/" in arg:
            year, month = arg.split("/")
            # importing WeatherReport class here due to circular import issues
            from handlers.weather_report import WeatherReport
            arg_list = [file_path, year, month]

            report = WeatherReport(arg_list)
            report.display_monthly_report()
            report.generate_monthly_report(year, month, "report.txt")

def read_year_month(arg_list):
    folder, data, year, month = arg_list
    Flag = False

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and year in file.name and MONTH_MAP[month] in file.name:
            data = read_single_file(data, file)

            Flag = True
            break

    if not Flag:
        print("Data not Found!")
        exit()

    return data

def read_year(arg_list):
    folder, data, year, month = arg_list

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and month is None and year in file.name:
            data = read_single_file(data, file)

    return data
