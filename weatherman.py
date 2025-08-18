import sys
import os

from utils.utils import make_year_report, make_month_report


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

    if len(args) >= 3 and args[1] == "-e":
        years = args[2:]

        arg_list = [file_path, years, month]
        make_year_report(arg_list)

    elif len(args) >= 3 and (args[1] == "-a" or args[1] == "-c"):
        arguments = args[2:]
        special_arg = args[1]

        arg_list = [file_path, arguments, special_arg]
        make_month_report(arg_list)

    else:
        print("Year or Month Not Provided.Kindly Provide Arguments")
        exit()


if __name__ == "__main__":
    main()
