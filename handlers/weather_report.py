from utils.calculate_reports import (calculate_max_temperature, calculate_min_temperature, calculate_max_humidity,
calculate_avg_lowest_temperature, calculate_avg_highest_temperature, calculate_avg_mean_humidity)


class YearlyWeatherReport:
    def __init__(self, file_path, year):
        self.file_path = file_path
        self.year = year

        self.max_temp = None
        self.max_temp_day = None

        self.min_temp = None
        self.min_temp_day = None

        self.max_humidity = None
        self.max_humidity_day = None

    def get_maximum_temperature(self):
        return calculate_max_temperature(self.file_path, self.year)

    def get_minimum_temperature(self):
        return calculate_min_temperature(self.file_path, self.year)

    def get_maximum_humidity(self):
        return calculate_max_humidity(self.file_path, self.year)

    def display(self):
        print(self.get_maximum_temperature())
        print(self.get_minimum_temperature())
        print(self.get_maximum_humidity())
        print("\n")

    def generate_report(self, year, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year} -----------\n")

            file.write(f"{self.get_maximum_temperature()}\n")
            file.write(f"{self.get_minimum_temperature()}\n")
            file.write(f"{self.get_maximum_humidity()}\n")


class MonthlyWeatherReport:
    def __init__(self, file_path, year, month):
        self.file_path = file_path
        self.year = year
        self.month = month

        self.avg_highest_temp = None
        self.avg_lowest_temp = None
        self.avg_mean_hum = None

    def get_avg_highest_temperature(self):
        return calculate_avg_highest_temperature(self.file_path, self.year, self.month)

    def get_avg_lowest_temperature(self):
        return calculate_avg_lowest_temperature(self.file_path, self.year, self.month)

    def get_avg_mean_humidity(self):
        return calculate_avg_mean_humidity(self.file_path, self.year, self.month)

    def display(self):
        print(self.get_avg_highest_temperature())
        print(self.get_avg_lowest_temperature())
        print(self.get_avg_mean_humidity())
        print("\n")

    def generate_report(self, year, month, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year}/{month} -----------\n")
            file.write(f"{self.get_avg_highest_temperature()}\n")
            file.write(f"{self.get_avg_lowest_temperature()}\n")
            file.write(f"{self.get_avg_mean_humidity()}\n")
