import os


class FileReader:
    def __init__(self, file_path, year):
        self.file_path = file_path
        self.year = year
        self.data = []

    def read_files(self):
        self.valid_year()

        with os.scandir(self.file_path) as folder:
            for file in folder:
                if file.is_file() and file.name.endswith(".txt") and self.year in file.name:
                    self.data = self.read_single_file(file, self.data)

        return list(self.data)

    #@staticmethod
    def read_single_file(self, file, data):
        with open(file.path, encoding="utf-8") as file:
            header = file.readline().strip().split(",")

            for line in file:
                values = line.split(",")
                row = {}

                for key, value in enumerate(header):
                    if key < len(values):
                        row[value] = values[key]
                data.append(row)

        return list(data)

    def valid_year(self):
        if int(self.year) < 2004 or int(self.year) > 2016:
            print("Year must be between 2004 and 2016")
            exit(0)
