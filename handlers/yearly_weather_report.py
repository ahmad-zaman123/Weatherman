from utils.calculate_reports import max_temperature, min_temperature, max_humidity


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

    def maximum_temperature(self):
        self.max_temp, self.max_temp_day = max_temperature(self.file_path, self.year)
        print(f"Highest: {self.max_temp}C on {self.max_temp_day}")

    def minimum_temperature(self):
        self.min_temp, self.min_temp_day = min_temperature(self.file_path, self.year)
        print(f"Lowest: {self.min_temp}C on {self.min_temp_day}")

    def maximum_humidity(self):
        self.max_humidity, self.max_humidity_day = max_humidity(self.file_path, self.year)
        print(f"Humidity: {self.max_humidity}% on {self.max_humidity_day}")

    def display(self):
        self.maximum_temperature()
        self.minimum_temperature()
        self.maximum_humidity()
        print("\n")

    def generate_report(self, year, output_file):
        with open(output_file, "a") as file:
            file.write(f"---------- {year} -----------\n")
            file.write(f"Highest: {self.max_temp}C on {self.max_temp_day}\n")
            file.write(f"Lowest: {self.min_temp}C on {self.min_temp_day}\n")
            file.write(f"Humidity: {self.max_humidity}% on {self.max_humidity_day}\n")
