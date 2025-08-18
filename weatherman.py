import sys
import os

from utils.utils import make_year_report, make_month_report, make_daily_report


def main():
    args = sys.argv[1:]
    if not args:
        print("Arguments Not Provided.Kindly Provide Arguments")
        exit()

    file_path = args[0]
    if not os.path.exists(file_path):
        print("Path does not exist.")
        exit()

    month = None
    years = []
    months_avg = []
    days_chart = []
    index = 1

    if len(args) < 3:
        print("Arguments Not Provided.Kindly Provide Arguments")
        exit()

    while index < len(args):

        if args[index] == "-e":
            index += 1

            while args[index] != "-a" and args[index] != "-c":
                years.append(args[index])
                index += 1
                if index == len(args):
                    break

            years_list = [file_path, years, month]
            make_year_report(years_list)

        elif args[index] == "-a":
            index += 1

            while args[index] != "-e" and args[index] != "-c":
                months_avg.append(args[index])
                index += 1
                if index == len(args):
                    break

            months_list = [file_path, months_avg]
            make_month_report(months_list)

        elif args[index] == "-c":
            index += 1

            while args[index] != "-e" and args[index] != "-a":
                days_chart.append(args[index])
                index += 1
                if index == len(args):
                    break

            days_chart_list = [file_path, days_chart]
            make_daily_report(days_chart_list)


if __name__ == "__main__":
    main()
