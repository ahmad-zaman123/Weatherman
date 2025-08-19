MONTH_MAP = {
    "1": "Jan",
    "2": "Feb",
    "3": "Mar",
    "4": "Apr",
    "5": "May",
    "6": "Jun",
    "7": "Jul",
    "8": "Aug",
    "9": "Sep",
    "10": "Oct",
    "11": "Nov",
    "12": "Dec"
}

WEATHER_MAP = {
    "max_temp" : "Max TemperatureC",
    "min_temp" : "Min TemperatureC",
    "max_hum" : "Max Humidity",
    "mean_hum" : " Mean Humidity",
}

WEATHER_ON_DAY_STRING = {
    "MAX_TEMP" : "Highest: {}C on {}",
    "MIN_TEMP" : "Lowest: {}C on {}",
    "MAX_HUM" : "Humidity: {}% on {}",
    "MAX_TEMP_AVG" : "Highest Average : {}C",
    "MIN_TEMP_AVG" : "Lowest Average : {}C",
    "MEAN_HUM_AVG" : "Average Mean Humidity: {}%",
    "TEMP_CHARTS" : "{} {}  {}C",
    "COMBINE_TEMP_CHARTS" : "{} {}  {}C - {}C"
}

SPECIFIERS = {
    "-e" : {"-a", "-c", "-b"},
    "-a" : {"-e", "-c", "-b"},
    "-c" : {"-e", "-a", "-b"},
    "-b" : {"-e", "-a", "-c"},
}
