import sys
import os

from handlers.monthly_weather_report import MonthlyWeatherReport
from handlers.yearly_weather_report import YearlyWeatherReport


def main():
    args = sys.argv[1:]
    if not args:
        print("Arguments Not Provided.Kindly Provide Arguments")
        exit()

    file_path = args[0]
    if not os.path.exists(file_path):
        print("Path does not exist.")
        exit()

    year = None
    month = None

    if len(args) >= 3 and args[1] == "-e":
        year = args[2:]
        for year in year:
            report = YearlyWeatherReport(file_path, year)
            report.display()
            report.generate_report(year, "report.txt")
        print("Report generated.")

    elif len(args) >= 3 and args[1] == "-a":
        arguments = args[2:]
        for arg in arguments:
            if "/" in arg:
                year, month = arg.split("/")
                report = MonthlyWeatherReport(file_path, year, month)
                report.display()
                #report.generate_report(year, month, "report.txt")
        print("Report generated.")
    else:
        print("Year or Month Not Provided.Kindly Provide Arguments")
        exit()


if __name__ == "__main__":
    main()
