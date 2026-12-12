"""Pre-build the calendar cache for the years most likely to be requested."""
from datetime import date

from api import get_calendar

year = date.today().year
for y in (year - 1, year, year + 1):
    get_calendar(y)
