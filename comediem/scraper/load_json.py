"""
Loads previously parsed shows from target_date
at path ./Daily Outputs/Json/All/<target_date>.json
"""

# Imported libraries
import json, re
from datetime import *
from comediem.classes.show import Show

# Load function
def load(path:str):
    shows = json.load(open(path))
    sorted_shows = list()
    for s in shows:
    
        # Grooms for lineup = null
        if not s["lineup"]: s["lineup"] = list()

        json_show = Show(
            album_recording = s["album_recording"] if "album_recording" in s else False,
            and_more = s["and_more"] if "and_more" in s else False,
            comment = s["comment"] if "comment" in s else None,
            date = s["date"], #date
            datetime_ = datetime.strptime(s["datetime_"], "%Y-%m-%dT%H:%M:%S"), #datetime 
            day_of_week = s["day_of_week"], # day_of_week
            favorite_show = s["favorite_show"], # favorite_show
            headliner = s["headliner"] if "headliner" in s else False,
            hosted_by = s["hosted_by"] if "hosted_by" in s else False,
            lineup = s["lineup"], #lineup
            month_day = s["month_day"], #month_day
            neighborhood = s["neighborhood"] if "neighborhood" in s else None, #neighborhood
            name = s["name"], #name
            price = s["price"], #price
            promo = s["promo"] if "promo" in s else None,
            roast_battle = s["roast_battle"], #roast_battle
            sold_out = s["sold_out"] if "sold_out" in s else False, #sold out
            secret_lineup = s["secret_lineup"] if "secret_lineup" in s else False, # secret_lineup
            time = s["time"], #time
            two_drink_min = s["two_drink_min"] if "two_drink_min" in s else False, #twodrinkmin
            tickets_link = s["tickets_link"] if "tickets_link" in s else None, #tickets_link
            venue = s["venue"] #venue
        )
        
        sorted_shows.append(json_show)
    return sorted_shows