from datetime import datetime

from handlers.read_yearly_files import FileReader


def calculate_max_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()

    attribute = "Max TemperatureC"
    max_temp, temp_day = get_weather_extremes(data, attribute)

    return f"Highest: {max_temp}C on {temp_day}"

def calculate_min_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()

    attribute = "Min TemperatureC"
    min_temp, temp_day = get_weather_extremes(data, attribute)

    return f"Lowest: {min_temp}C on {temp_day}"

def calculate_max_humidity(file_path, year):
    file = FileReader(file_path, year)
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
