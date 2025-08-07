from datetime import datetime
from read_files import read_year

# Calculate the highest temperature of year
def max_temperature(p,year):

    data = list(read_year(p, year))
    max_temp_year = {}

    max_temp = float('-inf')
    day_format = '%Y-%m-%d'
    day = ''

    for i in range(len(data)):
        if data[i]['Max TemperatureC'] == '':
            continue
        else:
            if max_temp < int(data[i]['Max TemperatureC']):
                max_temp = int(data[i]['Max TemperatureC'])
                day = datetime.strptime(data[i]['PKT'],day_format)

        temp_day = day.strftime('%B %d')
        max_temp_year[max_temp] = temp_day

    max_temp_of_year = max(max_temp_year)
    temp_date = max_temp_year[max_temp_of_year]

    print(f'Highest : {max_temp_of_year}C on {temp_date}')


# Calculate the lowest temperature of year
def min_temperature(p,year):

    data = list(read_year(p, year))
    min_temp_year = {}

    min_temp = float('inf')
    day_format = '%Y-%m-%d'
    day = ''

    for i in range(len(data)):
        if data[i]['Min TemperatureC'] == '':
            continue
        else:
            if min_temp > int(data[i]['Min TemperatureC']):
                min_temp = int(data[i]['Min TemperatureC'])
                day = datetime.strptime(data[i]['PKT'],day_format)

    temp_day = day.strftime('%B %d')
    min_temp_year[min_temp] = temp_day

    min_temp_of_year = max(min_temp_year)
    temp_date = min_temp_year[min_temp_of_year]

    print(f'Lowest : {min_temp}C on {temp_date}')


# Calculate the highest humidity of year
def max_humidity(p, year):

    data = list(read_year(p, year))
    max_hum_year = {}

    max_hum = float('-inf')
    day_format = '%Y-%m-%d'
    day = ''

    for i in range(len(data)):
        if data[i]['Max Humidity'] == '':
            continue
        else:
            if max_hum < int(data[i]['Max Humidity']):
                max_hum = int(data[i]['Max Humidity'])
                day = datetime.strptime(data[i]['PKT'],day_format)

    temp_day = day.strftime('%B %d')
    max_hum_year[max_hum] = temp_day

    max_hum_of_year = max(max_hum_year)
    hum_date = max_hum_year[max_hum_of_year]

    print(f'Humidity : {max_hum_of_year}% on {hum_date}')

