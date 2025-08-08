from datetime import datetime
from read_files import read_year


# Calculate the highest temperature of year
def max_temperature(file_path, year):
    data = list(read_year(file_path, year))
    max_temp = None
    day_format = "%Y-%m-%d"
    day = ""

    for index in range(len(data)):
        if data[index]["Max TemperatureC"] == "":
            continue
        else:
            if max_temp is None or max_temp < int(data[index]["Max TemperatureC"]):
                max_temp = int(data[index]["Max TemperatureC"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    temp_day = day.strftime("%B %d")
    print(f"Highest : {max_temp}C on {temp_day}")

# Calculate the lowest temperature of year
def min_temperature(file_path, year):
    data = list(read_year(file_path, year))
    min_temp = None
    day_format = "%Y-%m-%d"
    day = ""

    for index in range(len(data)):
        if data[index]["Min TemperatureC"] == "":
            continue
        else:
            if min_temp is None or min_temp > int(data[index]["Min TemperatureC"]):
                min_temp = int(data[index]["Min TemperatureC"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    temp_day = day.strftime("%B %d")
    print(f"Lowest : {min_temp}C on {temp_day}")

# Calculate the highest humidity of year
def max_humidity(file_path, year):
    data = list(read_year(file_path, year))
    max_hum = None
    day_format = "%Y-%m-%d"
    day = ""

    for index in range(len(data)):
        if data[index]["Max Humidity"] == "":
            continue
        else:
            if max_hum is None or max_hum < int(data[index]["Max Humidity"]):
                max_hum = int(data[index]["Max Humidity"])
                day = datetime.strptime(data[index]["PKT"], day_format)

    hum_day = day.strftime("%B %d")
    print(f"Humidity : {max_hum}% on {hum_day}")
