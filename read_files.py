import os


def read_files(file_path, year):
    if int(year) < 2004 or int(year) > 2016:
        print("Year must be between 2004 and 2016")
        exit(0)

    data = []
    with os.scandir(file_path) as directory:
        for entry in directory:
            if entry.is_file() and entry.name.endswith(".txt") and year in entry.name:
                data = read_single_file(entry, data)

    return list(data)

def read_single_file(entry,data):
    with open(entry.path, encoding="utf-8") as file:
        header = file.readline().strip().split(",")
        for line in file:
            values = line.split(",")
            row = {}

            for i, column in enumerate(header):
                if i < len(values):
                    row[column] = values[i]

            data.append(row)
    return list(data)
