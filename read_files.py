import os

def read_year(p,year):
    if int(year) < 2004 or int(year) > 2016:
        print('Year must be between 2004 and 2016')
        exit(0)

    data = []
    with os.scandir(p) as es:
        for e in es:
            if e.is_file() and e.name.endswith('.txt'):
                if year in e.name:
                    with open(e.path, encoding='utf-8') as file:
                        # print(f.read().strip())
                        header = file.readline().strip().split(',')

                        for line in file:
                            values = line.split(',')

                            # Create dictionary with header keys
                            row = {}
                            for i, column in enumerate(header):
                                if i < len(values):
                                    row[column] = values[i]

                            data.append(row)
    return list(data)