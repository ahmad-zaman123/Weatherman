from utils.utils import get_weather_extreme, get_weather_average, create_weather_charts, create_combine_daily_charts, \
    create_combine_weather_charts
from constants import WEATHER_MAP, MONTH_MAP

class WeatherReport:
    def __init__(self, arg_list):
        self.arg_list = arg_list
        self.file_path, self.year, self.month = self.arg_list

    def get_maximum_temperature(self):
        return get_weather_extreme(self.arg_list, WEATHER_MAP["max_temp"])

    def get_minimum_temperature(self):
        return get_weather_extreme(self.arg_list, WEATHER_MAP["min_temp"])

    def get_maximum_humidity(self):
        return get_weather_extreme(self.arg_list, WEATHER_MAP["max_hum"])

    def get_avg_highest_temperature(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["max_temp"])

    def get_avg_lowest_temperature(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["min_temp"])

    def get_avg_mean_humidity(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["mean_hum"])

    def get_daily_temperature_charts(self):
        return create_weather_charts(self.arg_list)

    def get_daily_combine_temperature_charts(self):
        return create_combine_weather_charts(self.arg_list)

    def display_yearly_report(self):
        if not (self.get_maximum_temperature()):
            print("Data for this year is not available")
            return None

        print(self.get_maximum_temperature())
        print(self.get_minimum_temperature())
        print(self.get_maximum_humidity())
        print("\n")

    def display_monthly_report(self):
        if not (self.get_avg_highest_temperature()):
            print("Data for this month is not available")
            return None

        print(self.get_avg_highest_temperature())
        print(self.get_avg_lowest_temperature())
        print(self.get_avg_mean_humidity())
        print("\n")

    def display_daily_charts(self):
        data = self.get_daily_temperature_charts()
        if not data:
            print("Data for this month is not available")
            return None

        print(f"{MONTH_MAP[self.month]} {self.year}")
        for row in data:
            print(row)
        print("\n")

    def display_combine_daily_charts(self):
        data = self.get_daily_combine_temperature_charts()
        if not data:
            print("Data for this month is not available")
            return None

        print(f"{MONTH_MAP[self.month]} {self.year}")
        for row in data:
            print(row)
        print("\n")
