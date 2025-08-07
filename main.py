import os
import sys
from task01 import *

#file_path = r"C:\Users\HP 650 G6\Desktop\Weatherman\weather_files"

def main():

    args = sys.argv[1:]

    if not args:
        print('No arguments provided.')
        return

    directory = args[0]

    if not os.path.exists(directory):
        print('Directory not found.')
        return

    year = None

    if len(args) >= 3 and args[1] == '-e':
        year = args[2]

    if year:
        # TASK 01
        print('---------------------------------')
        max_temperature(directory, year)
        min_temperature(directory, year)
        max_humidity(directory, year)
        print('---------------------------------')
    else:
        print('No years provided.')


if __name__ == '__main__':
    main()
