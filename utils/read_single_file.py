def read_single_file(data, file):
    with open(file.path, encoding="utf-8") as file:
        header = file.readline().strip().split(",")

        for line in file:
            values = line.split(",")
            row = {}

            for key, value in enumerate(header):
                if key < len(values):
                    row[value] = values[key]
            data.append(row)

    return data
