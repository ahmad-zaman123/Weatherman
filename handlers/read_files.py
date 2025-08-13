import os


class FileReader:
    def __init__(self, file_path, year, month):
        self.file_path = file_path
        self.year = year
        self.month = month
        self.data = []

    def read_files(self):
        self.validate_year_month()
        month_dict = {"1" : "Jan", "2" : "Feb", "3" : "Mar", "4" : "Apr", "5" : "May", "6" : "Jun",
                      "7" : "Jul", "8" : "Aug", "9" : "Sep", "10" : "Oct", "11" : "Nov", "12" : "Dec"}
        flag = False

        with os.scandir(self.file_path) as folder:
            for file in folder:
                if file.is_file() and file.name.endswith(".txt"):
                    if self.year in file.name and month_dict[self.month] in file.name:
                        self.data = self.read_single_file(file)
                        flag = True

        if not flag:
            print("Data not Found!")
            exit(0)

        return self.data

    def read_single_file(self, file):
        with open(file.path, encoding="utf-8") as file:
            header = file.readline().strip().split(",")
            for line in file:
                values = line.split(",")
                row = {}

                for key, value in enumerate(header):
                    if key < len(values):
                        row[value] = values[key]
                self.data.append(row)

        return self.data

    def validate_year_month(self):
        if int(self.year) < 2004 or int(self.year) > 2016 or int(self.month) < 1 or int(self.month) > 12:
            print("Data not Found!")
            exit()
