"""
The following function parses https://greatestshowever.com/
"""

# Imported libraries
from doctest import OPTIONFLAGS_BY_NAME
from turtle import forward
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global Variables
year = 2022

month_map = {
	"1":"Jan.",
	"2":"Feb.",
	"3":"Mar.",
	"4":"Apr.",
	"5":"May",
	"6":"Jun.",
	"7":"Jul.",
	"8":"Aug.",
	"9":"Sept.",
	"10":"Oct.",
	"11":"Nov.",
	"12":"Dec."
}

# Function
def parse():
	print("Entering barbershop.py")
	url = "https://greatestshowever.com/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Alternating rows have 1) show information 2) link to tickets, repeat
	rows = soup.find_all("div", class_="pix-inner")
	for r in range(0, len(rows)):
		if r%2 == 0: # Show info
			# Find dow, date, time
			text = rows[r].find("span", class_="pix_edit_text").text.split()
			if text[0] != "Buy": continue
			dow, date_raw, time_raw, ampm = text[3], text[4], text[6], text[7].upper()
			date = "{}-{}-{}".format(date_raw.split("/")[0].zfill(2), date_raw.split("/")[1].zfill(2), year)
			time = f"{time_raw} {ampm}"

			# Find month_day
			month, day = date.split("-")[:2]
			month_abr = month_map[month]
			tag = day[-1]
			if tag == "1" and day != "11": tag = "st"
			elif tag == "2" and day != "12": tag = "nd"
			elif tag == "3" and day != "13": tag = "rd"
			else: tag = "th"
			day = day.lstrip("0")
			month_day = f"{month_abr} {day}{tag}"

			# Find datetime
			format_date = '%m-%d-%Y-%I:%M %p'
			datetime_ = datetime.strptime(f"{date}-{time}", format_date)

			# Find price
			price = None
			if dow == "Thursday": price = 15
			elif dow == "Friday":
				if time == "8:30 PM": price = 27
				if time == "10:30 PM": price = 27
			elif dow == "Saturday":
				if time == "7:15 PM": price = 23
				if time == "8:45 PM": price = 33
				if time == "10:30 PM": price = 27
			if not price: print("(E): parsers/barbershop.py - Time not found for price")

			ticket_link = "https://www.eventbrite.com/o/greatestshowevercom-10025720196"

			# Build show obj
			show = Show(
				address="174 E 2nd St, New York, NY 10009",
				comment="BYOB",
				date=date,
				datetime_=datetime_,
				day_of_week=dow,
				hosted_by=True,
				lineup=["Ronnie Lordi"],
				month_day=month_day,
				name="The Barbershop",
				neighborhood="LES",
				price=price,
				time=time,
				tickets_link=ticket_link,
				venue="Original Barbershop (LES)",
			)
			shows.append(show)
	return(shows)