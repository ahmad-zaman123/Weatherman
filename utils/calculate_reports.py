from datetime import datetime

from handlers.read_files import FileReader


def max_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()
    attribute = "Max TemperatureC"

    return get_weather_extremes(data, attribute)

def min_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()
    attribute = "Min TemperatureC"

    return get_weather_extremes(data, attribute)

def max_humidity(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()
    attribute = "Max Humidity"

    return get_weather_extremes(data, attribute)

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
