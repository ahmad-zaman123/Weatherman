import argparse

from handlers.read_files import FileReader
from utils.utils import (calculate_yearly_summary, calculate_monthly_averages, show_yearly_summary,
show_monthly_averages,make_temperature_chart, show_temperature_chart, make_combined_chart, show_combined_chart)


def main():
    parser = argparse.ArgumentParser(
        description="Weatherman CLI",
        usage="%(prog)s file_path [-e YEAR] [-a YEAR/MONTH] [-c YEAR/MONTH] [-b YEAR/MONTH]"
    )

    parser.add_argument("file_path")
    parser.add_argument(
        "-e", "--extreme", nargs="+",
        help="Year(s) for extreme weather reports. "
             "Example: -e 2004"
    )

    parser.add_argument(
        "-a", "--average", nargs="+",
        help="Year(s) or month(s) for average weather reports. "
             "Example: -a 2006/7"
    )

    parser.add_argument(
        "-c", "--charts", nargs="+",
        help="Year(s) or month(s) for chart reports. "
             "Example: -c 2007/5"
    )

    parser.add_argument(
        "-b", "--combine_charts", nargs="+",
        help="Year(s) or month(s) for combined chart reports. "
             "Example: -b 2006/9"
    )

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
                    results = make_temperature_chart(data)
                    show_temperature_chart(results)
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
