"""
The following function parses https://www.cysknyc.com/tickets
"""

# Imported libraries
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global variabes
days_of_week = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]

calendar = {
	"Jan":"01",
	"January":"01",
	"Feb":"02",
	"February":"02",
	"Mar":"03",
	"March":"03",
	"Apr":"04",
	"April":"04",
	"May":"05",
	"Jun":"06",
	"June":"06",
	"Jul":"07",
	"July":"07",
	"Aug":"08",
	"August":"08",
	"Sept":"09",
	"September":"09",
	"Oct":"10",
	"October":"10",
	"Nov":"11",
	"November":"11",
	"Dec":"12",
	"December":"12"
}

abbr = {
    "JANUARY":"Jan.",
    "FEBRUARY":"Feb.",
    "MARCH":"Mar.",
    "APRIL":"Apr.",
    "MAY":"May",
    "JUNE":"Jun.",
    "JULY":"Jul.",
    "AUGUST":"Aug.",
    "SEPTEMBER":"Sept.",
    "OCTOBER":"Oct.",
    "NOVEMBER":"Nov.",
    "DECEMBER":"Dec."
}

year = 2022

# Parse function
def parse():
    print("Entering cysk.py")
    url = "https://www.cysknyc.com/tickets"
    page = requests.get(url)
    soup = BeautifulSoup(page.content, "html.parser")
    events = soup.find_all("div", class_="sqs-block html-block sqs-block-html")
    
    # Print lineups
    lineups = list()
    lineup = list()
    cal_info = list()

    # Return list
    shows = list()

    # Parse events
    for event in events: # Website is simply paragraphs
        # Sets name
        name = "CYSK"

        # Sets time
        time = "9:00 PM"

        # Finds datetime, lineup
        data = event.find_all("p", style="white-space:pre-wrap;")
        info = [d.text for d in data]
        for d in info:
            if any(x in d for x in abbr.keys()):
                # Append any existing lineups
                if len(lineup) > 1:
                    lineups.append(lineup)
                    lineup = list()

                # Find datetime
                dow, month, num_suffix = d.split()[:]
                cal_info.append((dow, month, num_suffix))
                # num = "".join([x for x in num_suffix if x.isnumeric()])
                # date = f"{calendar[month.title()]}-{num.zfill(2)}-{year}"
                # format_date = '%m-%d-%Y-%I:%M %p'
                # datetime_ = datetime.strptime(f"{date}-{time}", format_date)
                
                # datetimes_.append(datetime_)

                # Find day_of_week
                #day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

                # Find month_day
                #month_day = f"{abbr[month]} {num_suffix.lower()}"

            # Find lineup
            else:
                if d != None and len(d)>0:
                    if "SUBJECT TO CHANGE" in d.upper(): continue
                    if "SPECIAL EVENT" in d.upper(): continue
                    c0 = d.upper()
                    c1 = c0.split("(")[0].strip() if "(" in c0 else c0
                    c2 = c1.replace("AND ", "") if "AND " in c1 else c1
                    c3 = c2.replace("HOSTED BY: ", "") if "HOSTED BY: " in c2 else c2
                    c4 = c3.replace("HOSTED BY ", "") if "HOSTED BY " in c3 else c3
                    c5 = c4.replace("FEAT. ","") if "FEAT. " in c4 else c4
                    lineup.append(c5) # need to skip "" entries
    # end case
    lineups.append(lineup) # Need (!)

    # Build show objs
    for l in range(0, len(lineups)):
        target_lineup = lineups[l]
        tup = cal_info[l][:]
        dow, month, num_suffix = tup[0], tup[1], tup[2]

        # day_of_week = target_datetime.strftime('%A') # Monday, Tuesday, etc.
        num = "".join([x for x in num_suffix if x.isnumeric()])
        date = f"{calendar[month.title()]}-{num.zfill(2)}-{year}"
        format_date = '%m-%d-%Y-%I:%M %p'
        datetime_ = datetime.strptime(f"{date}-{time}", format_date)
        
        # Find day_of_week
        day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

        # Find month_day
        month_day = f"{abbr[month]} {num_suffix.lower()}"

        show = Show(
            address="200 N 14th St, Brooklyn, NY 11249",
            date=date,
            datetime_=datetime_,
            day_of_week=day_of_week,
            lineup=target_lineup,
            month_day=month_day,
            name="CYSK",
            neighborhood="Williamsburg-Greenpoint",
            price="10" if day_of_week=="Saturday" else "5",
            tickets_link="https://www.cysknyc.com/tickets",
            time=time,
            two_drink_min=False,
            venue="The Gutter"
        )
        shows.append(show)
    return shows