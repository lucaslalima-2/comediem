"""
The following function parses http://thestandnyc.com/shows.
"""

import requests
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global Variables
calendar = {
	"January":"01",
	"February":"02",
	"March":"03",
	"April":"04",
	"May":"05",
	"June":"06",
	"July":"07",
	"August":"08",
	"September":"09",
	"October":"10",
	"November":"11",
	"December":"12"
}

month_map = {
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

year = 2023

# Analyze function
def analyze(events):
	shows = list()
	for event in events:
		# Find name
		name = event.find("a", href=True).text

		# Truncate name
		if " COMEDY" in name.upper():
			name = "".join(name.upper().split("COMEDY")[0]).title().strip()
		elif " W/ " in name.upper():
			name = "".join(name.upper().split( "W/ ")[0]).title().strip()
		if "CHANEL IN THE CITY" in name.upper(): name = "The Allstars"
		if "NICK & PETER" in name.upper(): name = "Nick & Peter With Friends"
		
		# Find lineup
		lineup = list()
		lineup = [c.text for c in event.find_all("div", class_="col-4 col-md-3 col-xl-2 lineup-item") ]

		# Truncate name for show's named w/ all comedian names
		name_list = name.split(", ")
		for l in lineup:
			if l in name_list:
				name_list.remove(l)
		if len(name_list) > 0:
			if "MORE!" in name_list[0].upper():
				name = "The Stand"

		# Find date
		d = event.find_all("span", class_="show_date")[0].text
		date = f"{calendar[d.split()[0]]}-{d.split()[1].zfill(2)}-{year}"

		# Find month_day
		month_abr = month_map[d.split()[0]] # d = September 11
		day, tag = d.split()[1], d.split()[1][-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {day}{tag}"

		# Find time
		time = " ".join(event.find_all("span", class_="show_date")[1].text.split()[0:2])
		
		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find price
		price = event.find("div", class_="price").text
		price = "".join(["0" if "FREE" in price.upper() else price.replace("$","")])

		# Find room
		room = event.find("span", class_="list-show-room").text
		if "MAIN" in room.upper(): room = "Main"
		elif "UPSTAIRS" in room.upper(): room = "Upstairs"
		else:
			print(name)
			print(room)
			print("(E): stand_nyc.py - ROOM NOT FOUND.")

		# Find tickets_link
		tickets_link = event.find("h2", class_="showtitle").find("a")["href"]

		# Find sold_out
		if event.find("span", class_="btn btn-outline-danger the-ticket"):
			sold_out = True
		elif event.find("span", class_="btn btn-block btn-outline-danger the-ticket"):
			sold_out = True
		else:
			sold_out = False
		#sold_out = True if event.find("span", class_="btn btn-block btn-outline-danger the-ticket") else False

		# Create show object
		show = Show(
			address="116 E 16th St, New York, NY 10003",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			neighborhood="Union Square",
			price=price,
			room=room,
			sold_out=sold_out,
			time=time,
			two_drink_min=False,
			tickets_link=tickets_link,
			venue="The Stand")
		shows.append(show)
	return shows

# Parse function
def parse():
	print("Entering stand_nyc.py")
	url = "https://thestandnyc.com/shows/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Find name - first event has class_="row show_row first week"
	first_events = soup.find_all("div", class_="row show_row first_week")
	shows += analyze(first_events)

	# All Subsequent events
	events = soup.find_all("div", class_="row show_row")
	shows += analyze(events)
	return shows