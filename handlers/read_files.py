import os


class FileReader:
    def __init__(self, arg_list):
        self.file_path, self.year, self.month = arg_list
        self.data = []

    def read_files(self):

        with os.scandir(self.file_path) as folder:
            arg_list = [folder, self.data, self.year, self.month]

            # Executing this if month value is present in script
            if self.month is not None:

                # Importing read_year_month function here due to circular import issues
                from utils.utils import read_year_month
                self.data = read_year_month(arg_list)

            else:

                # Importing read_year function here due to circular import issues
                from utils.utils import read_year
                self.data = read_year(arg_list)

        return self.data
