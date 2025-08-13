from utils.utils import (calculate_max_temperature, calculate_min_temperature, calculate_max_humidity,
calculate_avg_lowest_temperature, calculate_avg_highest_temperature, calculate_avg_mean_humidity)


class WeatherReport:
    def __init__(self, file_path, year, month):
        self.file_path = file_path
        self.year = year
        self.month = month

    def get_maximum_temperature(self):
        return calculate_max_temperature(self.file_path, self.year)

    def get_minimum_temperature(self):
        return calculate_min_temperature(self.file_path, self.year)

    def get_maximum_humidity(self):
        return calculate_max_humidity(self.file_path, self.year)

    def get_avg_highest_temperature(self):
        return calculate_avg_highest_temperature(self.file_path, self.year, self.month)

    def get_avg_lowest_temperature(self):
        return calculate_avg_lowest_temperature(self.file_path, self.year, self.month)

    def get_avg_mean_humidity(self):
        return calculate_avg_mean_humidity(self.file_path, self.year, self.month)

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

    def generate_yearly_report(self, year, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year} -----------\n")

            file.write(f"{self.get_maximum_temperature()}\n")
            file.write(f"{self.get_minimum_temperature()}\n")
            file.write(f"{self.get_maximum_humidity()}\n")

    def generate_monthly_report(self, year, month, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year}/{month} -----------\n")

            file.write(f"{self.get_avg_highest_temperature()}\n")
            file.write(f"{self.get_avg_lowest_temperature()}\n")
            file.write(f"{self.get_avg_mean_humidity()}\n")
