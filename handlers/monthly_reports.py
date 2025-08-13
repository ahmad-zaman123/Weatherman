from utils.calculate_reports import (calculate_avg_highest_temperature, calculate_avg_lowest_temperature,
calculate_avg_mean_humidity)


class MonthlyWeatherReport:
    def __init__(self, file_path, year, month):
        self.file_path = file_path
        self.year = year
        self.month = month

        self.avg_highest_temp = None
        self.avg_lowest_temp = None
        self.avg_mean_hum = None

    def get_average_highest_temperature(self):
        return calculate_avg_highest_temperature(self.file_path, self.year, self.month)

    def get_average_lowest_temperature(self):
        return calculate_avg_lowest_temperature(self.file_path, self.year, self.month)

    def get_average_mean_humidity(self):
        return calculate_avg_mean_humidity(self.file_path, self.year, self.month)

    def display(self):
        print(self.get_average_highest_temperature())
        print(self.get_average_lowest_temperature())
        print(self.get_average_mean_humidity())
        print("\n")

    def generate_report(self, year, month, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year}/{month} -----------\n")
            file.write(f"{self.get_average_highest_temperature()}\n")
            file.write(f"{self.get_average_lowest_temperature()}\n")
            file.write(f"{self.get_average_mean_humidity()}\n")
