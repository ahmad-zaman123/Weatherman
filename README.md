# 🌤️ Weather Man — Weather Report Generator

Dataset can be downloaded from [here](https://drive.google.com/file/d/1nu_ufYsrrXZfcPColXSpPYJB7-xIpkE2/view?usp=drive_link)

## Weatherman — Yearly Summary Report

A Python script to display the **highest temperature**, **lowest temperature**, and **most humid day** for a given year.

### Usage
```bash
  python weatherman.py /path/to/files-dir -e year
```

### Example:
```bash
  python weatherman.py weather_files -e 2004
```

### Output:
```vbnet
  Highest: 29C on June 04
  Lowest:  0C on December 17
  Humid:  100% on December 16
```


## Weatherman — Monthly Averages Report

A Python script to display the **average highest temperature**, **average lowest temperature**, and **average mean humidity** for a given month.

### Usage
```bash
  python weatherman.py /path/to/files-dir -a year/month
```

### Example:
```bash
  python weatherman.py weather_files -a 2004/6 
```

### Output:
```vbnet
  Highest Average: 23C  
  Lowest Average: 21C  
  Average Mean Humidity: 53%
```


## Weatherman — Daily Temperature Charts

A Python script to display two horizontal bar charts. One for **highest temperature** and one for **lowest temperature**, for each day in a given month.

### Usage
```bash
  python weatherman.py /path/to/files-dir -c year/month
```

### Example:
```bash
  python weatherman.py weather_files -c 2010/3 
```

### Output:
```vbnet
  Mar 2010
  01   ++++++++ 8C 
  01   +++++ 5C 
  02   +++++++++++++++ 15C
  02   ++++++++ 8C
```


## Weatherman — Multiple Reports at Once

A Python script to display multiple reports at once for yearly summary, monthly averages and daily charts.

### Usage
```bash
  python weatherman.py /path/to/files-dir -c year/month -a year/month -e year
```

### Example:
```bash
  python weather_files -c 2009/10 -a 2007/8 -e 2005
```

### Output:
```vbnet
  Oct 2009
  01 ++++++++++++++++++++++++  24C
  01 +++++++++++++++++  17C
  02 ++++++++++++++++++++++++  24C
  02 +++++++++++++++++  17C
  
  Highest Average : 23C
  Lowest Average : 18C
  Average Mean Humidity: 79%
  
  Highest: 32C on June 18
  Lowest: 4C on December 01
  Humidity: 98% on July 10
```


## Weatherman — Combined Daily Bar Chart

A Python script to display one horizontal bar combining both the **highest temperature** and **lowest temperatures**, for each day in a given month.

### Usage
```bash
  python weatherman.py /path/to/files-dir -b year/month
```

### Example:
```bash
  python weatherman.py weather_files -b 2010/3 
```

### Output:
```vbnet
  Mar 2010
  01 +++++++++++++  5C - 8C
  02 +++++++++++++++++++++++  8C - 15C
  03 ++++++++++++  2C - 10C
  04 ++++++++  2C - 6C
```
