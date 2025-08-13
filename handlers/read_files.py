import os
from calendar import month

from utils.read_single_file import read_single_file
from utils.constants import MONTH_MAP


FLAG = False

class FileReader:
    def __init__(self, file_path, year, month):
        self.file_path = file_path
        self.year = year
        self.month = month
        self.data = []

    def read_files(self):
        self.validate_year()

        if self.month is not None:
            self.validate_month()

        with os.scandir(self.file_path) as folder:
            for file in folder:
                if file.is_file() and file.name.endswith(".txt") and self.year in file.name:
                    if self.month is not None and MONTH_MAP[self.month] in file.name:
                        self.data = read_single_file(self.data, file)
                        FLAG = True
                    else:
                        self.data = read_single_file(self.data, file)

        if self.month is not None:
            if not FLAG:
                print("Data not Found!")
                exit()

        return self.data

    def validate_year(self):
        if int(self.year) < 2004 or int(self.year) > 2016:
            print("Year must be between 2004 and 2016")
            exit()

    def validate_month(self):
        if int(self.month) < 1 or int(self.month) > 12:
            print("Month must be between 1 and 12!")
            exit()
