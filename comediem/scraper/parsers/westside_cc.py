"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

import requests, re, json
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from comediem.classes.show import Show
import pytz

# Global Variables
yr = 2022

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

abbrs = {
	"January":"Jan.",
	"February":"Feb.",
	"March":"Mar.",
	"April":"Apr.",
	"May":"May",
	"June":"Jun.",
	"July":"Jul.",
	"August":"Aug.",
	"September":"Sept.",
	"October":"Oct.",
	"November":"Nov.",
	"December":"Dec."
}

def groom(name, lineup):
	name_elements = [x.strip().upper() for x in name.split(",")]
	for l in lineup: # If name if made of only comedian names
		if l.upper() in name_elements:
			name_elements.remove(l.upper())
	if not name_elements:
		name = "Headliner Show"
	else:
		name = " ".join(name_elements).title()
	return name

# Function
def parse():
	print("Entering westside_cc.py")
	url = "https://www.westsidecomedyclub.com/"
	url_cal = "https://www.westsidecomedyclub.com/calendar"
	page = requests.get(url_cal)
	soup = BeautifulSoup(page.content, "html.parser")
	# events = soup.find_all("div", class_="day event") # wrong
	events = soup.find_all("div", class_="event-item visible-md visible-lg")

	# Return list
	shows = list()

	# Parsing
	for entry in events:
		# Find forward link
		f_route = entry.find("a")["href"]
		f_link = url + f_route

		# Find soup 2
		page2 = requests.get(f_link)
		soup2 = BeautifulSoup(page2.content, "html.parser")
		# j = soup2.find("script", type="application/ld+json").contents[0]
		# json_object = json.loads(j)[0]
		# event_info = soup2.find("div", class_="col-sm-12 col-sm-offset-0 col-xs-12")
		# print(event_info)
		event_info = soup2.find("script", type="application/ld+json")
		# print(event_info)
		json_object = json.loads(event_info.contents[0])[0]
		
		# Finds two_drink_min
		two_drink_min = True if any(x in json_object["description"].upper() for x in ["ONE ITEM MINIMUM", "TWO ITEM MINIMUM"]) else False

		# Finds name
		name = json_object["name"]

		# Finds lineup
		lineup = list()
		comedian_sections = soup2.find_all("div", class_="col-sm-2 col-xs-6 text-center comedian-image-container")
		if comedian_sections:
			for c in comedian_sections:
				lineup.append(c.find("p", class_="comedian-name").text)
		
		# Finds datetime_
		datetime_ = json_object["startDate"]

		# Finds tickets_link
		tickets_link = json_object["offers"]["url"]

		# Finds price
		price = int(float(json_object["offers"]["price"]))

		# Finds sold_out
		sold_out = False if json_object["offers"]["availability"] == "InStock" else True

		# datetime_ = datetime.strptime(datetime_, '%Y-%m-%dT%H-%I')
		datetime_ = datetime.fromisoformat(datetime_)
		# datetime_ = pytz.utc.localize(datetime_)
		# datetime_ = datetime_.replace(tzinfo=pytz.UTC)
		datetime_ = datetime_.replace(tzinfo=None)


		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find date
		date = datetime_.strftime("%m-%d-%Y")
		
		# Find month day
		day = datetime_.strftime("%d")
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{abbrs[datetime_.strftime('%B')]} {day.lstrip('0')}{tag}"

		# Find time
		time = f"{datetime_.strftime('%I').lstrip('0')}:{datetime_.strftime('%M')} {datetime_.strftime('%p')}"

		# Find venue
		venue = "West Side CC (UWS)"

		# Groom name
		if lineup:
			name = groom(name, lineup)

		# Build show object
		show = Show(
			address="201 West 75th Street New York, NY 10023",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			month_day=month_day,
			lineup=lineup,
			name=name,
			neighborhood="Upper West Side",
			price=price,
			tickets_link=tickets_link,
			time=time,
			two_drink_min=True,
			venue="West Side Comedy Club",
		)
		shows.append(show)
	return shows