from datetime import datetime

from Handlers.read_files import FileReader


def max_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()

    max_temp = None
    day_format = "%Y-%m-%d"
    day = None

    for index in range(len(data)):
        if data[index]["Max TemperatureC"] == "":
            continue
        else:
            if max_temp is None or max_temp < int(data[index]["Max TemperatureC"]):
                max_temp = int(data[index]["Max TemperatureC"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    temp_day = day.strftime("%B %d")

    return max_temp, temp_day

def min_temperature(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()

    min_temp = None
    day_format = "%Y-%m-%d"
    day = None

    for index in range(len(data)):
        if data[index]["Min TemperatureC"] == "":
            continue
        else:
            if min_temp is None or min_temp > int(data[index]["Min TemperatureC"]):
                min_temp = int(data[index]["Min TemperatureC"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    temp_day = day.strftime("%B %d")

    return min_temp, temp_day

def max_humidity(file_path, year):
    file = FileReader(file_path, year)
    data = file.read_files()

    max_hum = None
    day_format = "%Y-%m-%d"
    day = None

    for index in range(len(data)):
        if data[index]["Max Humidity"] == "":
            continue
        else:
            if max_hum is None or max_hum < int(data[index]["Max Humidity"]):
                max_hum = int(data[index]["Max Humidity"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    hum_day = day.strftime("%B %d")

    return max_hum, hum_day
