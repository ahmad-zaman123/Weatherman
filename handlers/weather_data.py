from dataclasses import dataclass
from typing import Optional


@dataclass
class WeatherData:
   weather_date : str
   max_temp : Optional[int]
   min_temp : Optional[int]
   max_hum : Optional[int]
   mean_hum : Optional[int]
