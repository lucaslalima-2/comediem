"""
Updates loaded weekly shows from ~/bin/weekly_shows.json
"""

# Import library
from datetime import datetime

# Global variables
month_map = {
	"01":"Jan.",
	"02":"Feb.",
	"03":"Mar.",
	"04":"Apr.",
	"05":"May",
	"06":"Jun.",
	"07":"Jul.",
	"08":"Aug.",
	"09":"Sept.",
	"10":"Oct.",
	"11":"Nov.",
	"12":"Dec."
}

# Builds month_day
def build_month_day(input_date):
    month, day, year = input_date.split("-")[:]
    month_abr = month_map[month]
    tag = day[-1]
    if tag == "1" and day != "11": tag = "st"
    elif tag == "2" and day != "12": tag = "nd"
    elif tag == "3" and day != "13": tag = "rd"
    else: tag = "th"
    day = day.lstrip("0")
    month_day = f"{month_abr} {day}{tag}"
    return month_day

# Updates weekly show entry
def update(input_date, loaded_shows):
    shows = list()
    for show in loaded_shows:
        # Build datetime from weekly show
        format_date = '%m-%d-%Y-%I:%M %p'
        datetime_ = datetime.strptime(f"{input_date}-{show.time}", format_date)
        # Update show's datetime_
        show.datetime_ = datetime_
        # Update show's month_day
        show.month_day = build_month_day(input_date)
        # Find day of week
        day_of_week = datetime_.strftime('%A')
        # Check if day of week matches weekly show
        if day_of_week == show.day_of_week:
            show.date = input_date
            # Updates select productions with back-to-back shows
            if show.name == "Momma's Boy": show.time = "7 + 9 PM"
            if show.name == "Freestyle": show.time = "7 + 9 PM"
            if show.name == "Baby Shower": show.time = "7 + 8:30 PM"
            shows.append(show)
    return shows