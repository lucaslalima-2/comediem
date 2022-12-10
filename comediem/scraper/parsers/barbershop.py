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

	# New approach
	rows = soup.find_all("div", class_="media")
	for r in rows:
		times = list()
		sold_out = False
		text_sections = r.find_all("div", class_="pix-inner")
		# Get info from sections
		for t in text_sections:
			if not t.find("span", class_="pix_edit_text"): continue
			first_word = t.find("span", class_="pix_edit_text").text.split()[0]
			text_raw = t.find("span", class_="pix_edit_text").text
			text = t.find("span", class_="pix_edit_text").text.split()
			if first_word.upper() == "SECRET": continue # Ignore this section
			elif first_word.upper() == "SOLD": sold_out = True
			else: # Target section
				if text_raw.count("&") > 1:
					dow, date_raw, time_1, time_2, ampm = text[3], text[4], text[6], text[8], text[9].upper()
					times.append(time_1)
					times.append(time_2)
				elif text_raw.count("&") == 1:
					dow, date_raw, time_1, ampm = text[3], text[4], text[6], text[7].upper()
					times.append(time_1)
				else: # "BUY TICKETS"
					continue
		
		#Find month_day
		date = "{}-{}-{}".format(date_raw.split("/")[0].zfill(2), date_raw.split("/")[1].zfill(2), year)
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
		for time in times:
			datetime_ = datetime.strptime(f"{date}-{time} {ampm}", format_date)

			# Find dow
			dow = datetime_.strftime("%A")

			# Build time_ampm
			time_ampm = f"{time} {ampm}"

			# Find price
			price = None
			if dow == "Thursday": price = 15
			elif dow == "Friday":
				if time_ampm == "8:30 PM": price = 27
				if time_ampm == "10:30 PM": price = 27
			elif dow == "Saturday":
				if time_ampm == "7:15 PM": price = 23
				if time_ampm == "8:00 PM": price = 30
				if time_ampm == "8:45 PM": price = 33
				if time_ampm == "10:00 PM": price = 27
				if time_ampm == "10:30 PM": price = 27
			if not price: print(f"(E): parsers/barbershop.py - Price not found for {dow} {time}.")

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
				neighborhood="East Village",
				price=price,
				sold_out=sold_out,
				time=time_ampm,
				tickets_link="https://www.eventbrite.com/o/greatestshowevercom-10025720196",
				venue="Original Barbershop",
			)
			shows.append(show)
	return(shows)