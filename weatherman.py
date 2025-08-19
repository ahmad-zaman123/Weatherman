import sys
import os

from utils.utils import make_year_report, make_month_report, create_daily_charts, create_combine_daily_charts, parse_args
from constants import SPECIFIERS


def main():
    args = sys.argv[1:]
    if not args:
        print("Arguments Not Provided.Kindly Provide Arguments")
        exit()

    file_path = args[0]
    if not os.path.exists(file_path):
        print("Path does not exist.")
        exit()

    if len(args) < 3:
        print("Arguments Not Provided.Kindly Provide Arguments")
        exit()

    index = 1

    while index < len(args):
        special_arg = args[index]

        if special_arg == "-e":
            years, index = parse_args(args, index + 1, SPECIFIERS[special_arg])
            make_year_report([file_path, years, None])

        elif special_arg == "-a":
            months, index = parse_args(args, index + 1, SPECIFIERS[special_arg])
            make_month_report([file_path, months])

        elif special_arg == "-c":
            day_chart, index = parse_args(args, index + 1, SPECIFIERS[special_arg])
            create_daily_charts([file_path, day_chart])

        elif special_arg == "-b":
            day_chart, index = parse_args(args, index + 1, SPECIFIERS[special_arg])
            create_combine_daily_charts([file_path, day_chart])

        else:
            index += 1


if __name__ == "__main__":
    main()
