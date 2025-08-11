import os

from Functions.read_single_file import read_single_file


class FileReader:
    def __init__(self, file_path, year):
        self.file_path = file_path
        self.year = year

    def read_files(self):
        if int(self.year) < 2004 or int(self.year) > 2016:
            print("Year must be between 2004 and 2016")
            exit(0)

        data = []
        with os.scandir(self.file_path) as folder:
            for entry in folder:
                if entry.is_file() and entry.name.endswith(".txt") and self.year in entry.name:
                    data = read_single_file(entry, data)

        return list(data)