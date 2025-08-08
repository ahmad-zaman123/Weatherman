import os
import sys

from yearly_reports import max_temperature, max_humidity,min_temperature


def main():
    args = sys.argv[1:]
    if not args:
        print("No arguments provided.")
        exit()

    directory = args[0]
    if not os.path.exists(directory):
        print("Directory not found.")
        exit()

    year = None
    if len(args) >= 3 and args[1] == "-e":
        year = args[2]

    if year:
        max_temp, max_temp_day = max_temperature(directory, year)
        print(f"Highest : {max_temp}C on {max_temp_day}")
        min_temp, min_temp_day = min_temperature(directory, year)
        print(f"Lowest : {min_temp}C on {min_temp_day}")
        max_hum, max_hum_day = max_humidity(directory, year)
        print(f"Humidity : {max_hum}% on {max_hum_day}")
    else:
        print("No argument of year provided in the script.Kindly provide a valid year argument.")
        exit()


if __name__ == "__main__":
    main()
