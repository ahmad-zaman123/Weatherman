import os


class FileReader:
    def __init__(self, arg_list):
        self.file_path, self.year, self.month = arg_list
        self.data = []

    def read_files(self):
        self.validate_year()

        if self.month is not None:
            self.validate_month()

        with os.scandir(self.file_path) as folder:
            arg_list = [folder, self.data, self.year, self.month]
            if self.month is not None:
                # importing read_year_month function here due to circular import issues
                from utils.utils import read_year_month
                self.data = read_year_month(arg_list)

            else:
                # importing read_year_month function here due to circular import issues
                from utils.utils import read_year
                self.data = read_year(arg_list)

        return self.data

    def validate_year(self):
        if int(self.year) < 2004 or int(self.year) > 2016:
            print("Year must be between 2004 and 2016")
            exit()

    def validate_month(self):
        if int(self.month) < 1 or int(self.month) > 12:
            print("Month must be between 1 and 12!")
            exit()
