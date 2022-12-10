"""
The following function parses https://www.lanterncomedy.com/#shows
"""

# Imported libraries
import requests, json
from bs4 import BeautifulSoup
from datetime import datetime
from comediem.classes.show import Show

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

yr = 2022

# Function
def parse():
	print("Entering comedy_shop.py")
	# url = "https://www.lanterncomedy.com/"
	url = "https://tockify.com/thecomedyshop/agenda" # Found this with INSPECT on url: "https://www.lanterncomedy.com/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Json has all information relative to the shows
	script = soup.find("script", type="application/ld+json")
	json_object = json.loads(script.contents[0])

	for event in json_object:
		# Finds name
		name = event["name"]
				
		# Find date
		d = event["startDate"].split("T")[0].split("-")
		date = "{}-{}-{}".format(d[1], d[2], d[0])
		hour, mins = event["startDate"].split("T")[1].split(":")[0:2]
		
		# Find time
		ampm = "".join(["PM" if int(hour)>12 else "AM"])
		hour = int(hour)%12
		time = f"{hour}:{mins} {ampm}"

		# Find datetime
		format_date = "%m-%d-%Y-%I:%M %p"
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find month_day
		month_abr = month_map[d[1]]
		tag = d[2]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {d[2]}{tag}"

		# Build show obj
		show = Show(
			address="167 Bleecker St New York, NY 10012",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			month_day=month_day,
			name=name,
			neighborhood="Greenwich Village",
			price="Lookup",
			tickets_link="https://www.lanterncomedy.com/",
			time=time,
			two_drink_min=True,
			venue="The Comedy Shop (Greenwich Village)"
		)
		shows.append(show)
	return shows