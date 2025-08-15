from utils.utils import get_weather_extremes, get_weather_average
from constants import WEATHER_MAP

class WeatherReport:
    def __init__(self, arg_list):
        self.arg_list = arg_list
        self.file_path, self.year, self.month = self.arg_list

    def get_maximum_temperature(self):
        return get_weather_extremes(self.arg_list, WEATHER_MAP["max_temp"])

    def get_minimum_temperature(self):
        return get_weather_extremes(self.arg_list, WEATHER_MAP["min_temp"])

    def get_maximum_humidity(self):
        return get_weather_extremes(self.arg_list, WEATHER_MAP["max_hum"])

    def get_avg_highest_temperature(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["max_temp"])

    def get_avg_lowest_temperature(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["min_temp"])

    def get_avg_mean_humidity(self):
        return get_weather_average(self.arg_list, WEATHER_MAP["mean_hum"])

    def display_yearly_report(self):
        print(self.get_maximum_temperature())
        print(self.get_minimum_temperature())
        print(self.get_maximum_humidity())
        print("\n")

    def display_monthly_report(self):
        print(self.get_avg_highest_temperature())
        print(self.get_avg_lowest_temperature())
        print(self.get_avg_mean_humidity())
        print("\n")

    def generate_yearly_report(self, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {self.year} -----------\n")

            file.write(f"{self.get_maximum_temperature()}\n")
            file.write(f"{self.get_minimum_temperature()}\n")
            file.write(f"{self.get_maximum_humidity()}\n")

    def generate_monthly_report(self, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {self.year}/{self.month} -----------\n")

            file.write(f"{self.get_avg_highest_temperature()}\n")
            file.write(f"{self.get_avg_lowest_temperature()}\n")
            file.write(f"{self.get_avg_mean_humidity()}\n")
