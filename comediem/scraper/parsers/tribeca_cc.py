"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

import requests, re, json
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global Variables
year = 2022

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

dow_map = {
	"Sat": "Saturday"
}

###
# Function
###
def parse():
	print("Entering tribeca_cc.py")
	url = "https://tribecacomedylounge.com/new-schedule/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")
	# events = soup.find_all("div", class_="day event")
	shows = list()
	
	# Find first event
	event = soup.find("div", class_="mmc-row mmc-default-bg mmc-outer-row mmc-column-padding-15")

	# Finds lineup
	links = event.find_all("a", href=True)
	if not links: return [] # No shows posted
	for l in links:
		text = l.text.split(",")
		if text[0] and text[0] != "Buy Tickets":
			lineup = [x.lstrip().rstrip(" & more") for x in text]
	
	# Finds month, day, dow, price, time
	meta_links = event.find_all("div", class_="meta meta-above")
	month, day, dow, price, time = None, None, None, None, None
	for m in meta_links:
		if m.find(class_="month"): month = m.find(class_="month").text
		if m.find(class_="day"): day = m.find(class_="day").text
		if m.find(class_="weekday"): dow = dow_map[m.find(class_="weekday").text]
		if m.find(class_="price"): price = m.find(class_="price").text
		if m.find(class_="time"): time = m.find(class_="time").text

	# Builds date
	date = f"{calendar[month]}-{day.zfill(2)}-{year}"

	# Find datetime
	format_date = '%m-%d-%Y-%I:%M %p'
	datetime_ = datetime.strptime(f"{date}-{time}", format_date)

	# Finds month_day
	tag = day[-1]
	if tag == "1" and day != "11": tag = "st"
	elif tag == "2" and day != "12": tag = "nd"
	elif tag == "3" and day != "13": tag = "rd"
	else: tag = "th"
	month_day = f"{month}. {day}{tag}"

	# Name
	name = "Headliner Show"

	# Create show object
	show = Show(
		date=date,
		datetime_=datetime_,
		day_of_week=dow,
		lineup=lineup,
		month_day=month_day,
		name=name,
		price=price,
		time=time,
		two_drink_min=True,
		venue="Tribeca Comedy Lounge"
	)
	shows.append(show)
	return shows