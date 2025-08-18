## Weatherman — Yearly Summary Report

A Python script to display the **highest temperature**, **lowest temperature**, and **most humid day** for a given year from weather data files.

**Download files from here** https://drive.google.com/file/d/1nu_ufYsrrXZfcPColXSpPYJB7-xIpkE2/view
### Usage
```bash
  python weatherman.py /path/to/files-dir -e YEAR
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

A Python script to display the **average highest temperature**, **average lowest temperature**, and **average mean humidity** for a given month from weather data files.

**Download files from here** https://drive.google.com/file/d/1nu_ufYsrrXZfcPColXSpPYJB7-xIpkE2/view
### Usage
```bash
  python weatherman.py /path/to/files-dir -a YEAR/MONTH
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

A Python script to display two horizontal bar charts. One for **highest temperature** and one for **lowest temperature**, for a given month from weather data files.

**Download files from here** https://drive.google.com/file/d/1nu_ufYsrrXZfcPColXSpPYJB7-xIpkE2/view
### Usage
```bash
  python weatherman.py /path/to/files-dir -c YEAR/MONTH
```

### Example:
```bash
  python weatherman.py weather_files -c 2010/3 
```

### Output:
```vbnet
  March 2010
  01   ++++++++ 8C 
  01   +++++ 5C 
  02   +++++++++++++++ 15C
  02   ++++++++ 8C
```