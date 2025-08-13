from handlers.read_monthly_files import FileReader


def calculate_avg_highest_temperature(file_path, year, month):
    file = FileReader(file_path, year, month)
    data = file.read_files()

    attribute = "Max TemperatureC"
    max_avg = get_weather_average(data, attribute)

    return f"Highest Average : {max_avg}C"

def calculate_avg_lowest_temperature(file_path, year, month):
    file = FileReader(file_path, year, month)
    data = file.read_files()

    attribute = "Min TemperatureC"
    min_avg = get_weather_average(data, attribute)

    return f"Lowest Average : {min_avg}C"


def calculate_avg_mean_humidity(file_path, year, month):
    file = FileReader(file_path, year, month)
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


