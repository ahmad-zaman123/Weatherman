from dataclasses import dataclass
from typing import List, Optional

from constants import WEATHER_ON_DAY_STRING, BAR_COLORS


@dataclass
class YearlySummary:
    max_temp: int
    max_temp_date : str

    min_temp: int
    min_temp_date : str

    max_hum : int
    max_hum_date : str

    def get_max_temp(self):
        return WEATHER_ON_DAY_STRING["MAX_TEMP"].format(self.max_temp, self.max_temp_date)

    def get_min_temp(self):
        return WEATHER_ON_DAY_STRING["MIN_TEMP"].format(self.min_temp, self.min_temp_date)

    def get_max_hum(self):
        return WEATHER_ON_DAY_STRING["MAX_HUM"].format(self.max_hum, self.max_hum_date)


@dataclass
class MonthlyAverages:
    max_temp_avg: int
    min_temp_avg: int
    mean_hum_avg: int

    def get_max_temp(self):
        return WEATHER_ON_DAY_STRING["MAX_TEMP_AVG"].format(self.max_temp_avg)

    def get_min_temp(self):
        return WEATHER_ON_DAY_STRING["MIN_TEMP_AVG"].format(self.min_temp_avg)

    def get_mean_hum(self):
        return WEATHER_ON_DAY_STRING["MEAN_HUM_AVG"].format(self.mean_hum_avg)


@dataclass
class DailyTemperatureChart:
    max_temp: List[Optional[int]]
    min_temp: List[Optional[int]]
    temp_date : List[Optional[str]]

    year : str
    month : str

    def get_temp_chart(self):
        print(f"{self.month} {self.year}")
        for temp in range(len(self.temp_date)):

            # Printing date, red '+' bars for max temperature, and its value
            print(
                WEATHER_ON_DAY_STRING["TEMP_CHARTS"].format(
                    self.temp_date[temp],

                    f"{BAR_COLORS['RED']}{'+' * self.max_temp[temp]}{BAR_COLORS['DEFAULT']}" if self.max_temp[temp] is not None else "",
                    self.max_temp[temp] if self.max_temp[temp] is not None else ""
                )
            )

            # Printing date, blue '+' bars for min temperature, and its value
            print(
                WEATHER_ON_DAY_STRING["TEMP_CHARTS"].format(
                    self.temp_date[temp],

                    f"{BAR_COLORS['BLUE']}{'+' * self.min_temp[temp]}{BAR_COLORS['DEFAULT']}" if self.min_temp[temp] is not None else "",
                    self.min_temp[temp] if self.min_temp[temp] is not None else ""
                )
            )


@dataclass
class CombineBarChart:
    max_temp: List[Optional[int]]
    min_temp: List[Optional[int]]
    temp_date: List[Optional[str]]

    year: str
    month: str

    def get_combine_bar_chart(self):
        print(f"{self.month} {self.year}")
        for temp in range(len(self.temp_date)):

            # Printing date, combined '+' bars for max and min temperature, and their values
            print(
                WEATHER_ON_DAY_STRING["COMBINE_TEMP_CHARTS"].format(
                    self.temp_date[temp],
                    '+' * (self.max_temp[temp] + self.min_temp[temp]) if self.max_temp[temp] is not None else "",

                    self.min_temp[temp] if self.max_temp[temp] is not None else "",
                    self.max_temp[temp] if self.min_temp[temp] is not None else "",
                )
            )
