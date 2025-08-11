import os
import sys

from Handlers.yearly_weather_report import YearlyWeatherReport


def main():
    args = sys.argv[1:]
    if not args:
        print("No arguments provided.")
        exit()

    files_path = args[0]
    if not os.path.exists(files_path):
        print("Directory not found.")
        exit()

    year = None
    if len(args) >= 3 and args[1] == "-e":
        year = args[2]

    if year:
        report = YearlyWeatherReport(files_path, year)
        report.display()
    else:
        print("No argument of year provided in the script.Kindly provide a valid year argument.")
        exit()


if __name__ == "__main__":
    main()
