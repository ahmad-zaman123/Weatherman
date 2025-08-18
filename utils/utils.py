from datetime import datetime

from handlers.read_files import FileReader
from constants import MONTH_MAP, WEATHER_ON_DAY_STRING, WEATHER_MAP


def get_weather_extreme(arg_list, attribute):
    file = FileReader(arg_list)
    data = file.read_files()

    day_format = "%Y-%m-%d"
    compare = max if "Max" in attribute else min

    weather_row = compare(
        (row for row in data if row[attribute] != ""),
        key=lambda x: int(x[attribute])
    )

    weather_value = int(weather_row[attribute])
    day = datetime.strptime(weather_row["PKT"], day_format)
    weather_day = day.strftime("%B %d")

    if attribute == "Max TemperatureC":
        return WEATHER_ON_DAY_STRING["MAX_TEMP"].format(weather_value, weather_day)
    elif attribute == "Min TemperatureC":
        return WEATHER_ON_DAY_STRING["MIN_TEMP"].format(weather_value, weather_day)
    elif attribute == "Max Humidity":
        return WEATHER_ON_DAY_STRING["MAX_HUM"].format(weather_value, weather_day)
    else :
        return None

def get_weather_average(arg_list, attribute):
    file = FileReader(arg_list)
    data = file.read_files()

    weather_values = [int(row[attribute]) for row in data if row[attribute] != ""]
    average = int(sum(weather_values) / len(weather_values)) if weather_values else None

    if attribute == "Max TemperatureC":
        return WEATHER_ON_DAY_STRING["MAX_TEMP_AVG"].format(average)
    elif attribute == "Min TemperatureC":
        return WEATHER_ON_DAY_STRING["MIN_TEMP_AVG"].format(average)
    elif attribute == " Mean Humidity":
        return WEATHER_ON_DAY_STRING["MEAN_HUM_AVG"].format(average)
    else :
        return None

def make_weather_chart(arg_list):
    file = FileReader(arg_list)
    data = file.read_files()

    day_format = "%Y-%m-%d"
    report = []

    for row in data:
        if row[WEATHER_MAP["max_temp"]] == "" and row[WEATHER_MAP["min_temp"]] == "":
            continue

        max_temp = int(row[WEATHER_MAP["max_temp"]])
        min_temp = int(row[WEATHER_MAP["min_temp"]])

        day = datetime.strptime(row["PKT"], day_format)
        temp_day = day.strftime("%d")

        report.append(WEATHER_ON_DAY_STRING["TEMP_CHARTS"].format(temp_day, "+" * max_temp, max_temp))
        report.append(WEATHER_ON_DAY_STRING["TEMP_CHARTS"].format(temp_day, "+" * min_temp, min_temp))

    return report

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
        # Importing WeatherReport class here due to circular import issues
        from handlers.weather_report import WeatherReport
        arg_list = [file_path, year, month]

        report = WeatherReport(arg_list)
        report.display_yearly_report()
        #report.generate_yearly_report("report.txt")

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
            #report.generate_monthly_report("report.txt")


def make_daily_report(arg_list):
    file_path, arguments = arg_list
    for arg in arguments:

        if "/" in arg:
            year, month = arg.split("/")
            # importing WeatherReport class here due to circular import issues
            from handlers.weather_report import WeatherReport

            arg_list = [file_path, year, month]
            report = WeatherReport(arg_list)

            report.display_daily_chart()
            # report.generate_daily_report("report.txt")


def read_year_month(arg_list):
    folder, data, year, month = arg_list
    flag = False

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and year in file.name and MONTH_MAP[month] in file.name:
            data = read_single_file(data, file)

            flag = True
            break

    if not flag:
        print("Data of this month is not available!")
        exit()

    return data

def read_year(arg_list):
    folder, data, year, month = arg_list

    for file in folder:
        if file.is_file() and file.name.endswith(".txt") and month is None and year in file.name:
            data = read_single_file(data, file)

    return data
