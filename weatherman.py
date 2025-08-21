import argparse

from handlers.read_files import FileReader
from utils.utils import (calculate_yearly_summary, calculate_monthly_averages, show_yearly_summary,
show_monthly_averages,make_temp_chart, show_temp_chart, make_combined_chart, show_combined_chart)


def main():
    parser = argparse.ArgumentParser(description = "Weatherman CLI")
    parser.add_argument("file_path", help="Path for Weather Files")

    parser.add_argument("-e", "--extreme", nargs="+", help = "Years for Extreme Reports" )
    parser.add_argument("-a", "--average", nargs="+", help="Year/Month for Average Reports")

    parser.add_argument("-c", "--charts", nargs="+", help="Year/Month for Chart Reports")
    parser.add_argument("-b", "--combine_charts", nargs="+", help="Year/Month for Combine Chart Reports")

    args = parser.parse_args()

    if args.extreme:
        for year in args.extreme:
            data = FileReader([args.file_path, year, None]).read_files()

            if data:
                results = calculate_yearly_summary(data)
                show_yearly_summary(results)
            else:
                print("Data for this year is not available")

    if args.average:
        for month in args.average:

            if "/" in month:
                year, month = month.split("/")
                data = FileReader([args.file_path, year, month]).read_files()

                if data:
                    results = calculate_monthly_averages(data)
                    show_monthly_averages(results)
                else:
                    print("Data for this month is not available")

    if args.charts:
        for month in args.charts:

            if "/" in month:
                year, month = month.split("/")
                data = FileReader([args.file_path, year, month]).read_files()

                if data:
                    results = make_temp_chart(data)
                    show_temp_chart(results)
                else:
                    print("Data for this month is not available")

    if args.combine_charts:
        for month in args.combine_charts:

            if "/" in month:
                year, month = month.split("/")
                data = FileReader([args.file_path, year, month]).read_files()

                if data:
                    results = make_combined_chart(data)
                    show_combined_chart(results)
                else:
                    print("Data for this month is not available")


if __name__ == "__main__":
    main()
