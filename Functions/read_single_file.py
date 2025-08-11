def read_single_file(entry, data):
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
