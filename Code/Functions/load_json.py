"""
Loads previously parsed shows from target_date
at path ./Daily Outputs/Json/All/<target_date>.json
"""

# Imported libraries
import json
from datetime import *
from Classes.Show import Show

# Load function
def load(path:str):
    shows = json.load(open(path))
    sorted_shows = list()
    for s in shows:
        json_show = Show(
            date = s["date"], #date
            datetime_ = datetime.strptime(s["datetime_"], "%Y-%m-%dT%H:%M:%S"), #datetime 
            day_of_week = s["day_of_week"], # day_of_week
            favorite_show = s["favorite_show"], # favorite_show
            lineup = s["lineup"], #lineup
            month_day = s["month_day"], #month_day
            name = s["name"], #name
            price = s["price"], #price
            roast_battle = s["roast_battle"], #roast_balle
            time = s["time"], #time
            two_drink_min = s["two_drink_min"], #twodrinkmin
            venue = s["venue"] #venue
        )
        sorted_shows.append(json_show)
    return sorted_shows