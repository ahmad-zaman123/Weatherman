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
        # TASK 01
        max_temperature(directory, year)
        min_temperature(directory, year)
        max_humidity(directory, year)
    else:
        print("No argument of year provided in the script.Kindly provide a valid year argument.")
        exit()


if __name__ == "__main__":
    main()
