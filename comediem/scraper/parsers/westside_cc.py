"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

import requests, re, json
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from comediem.classes.show import Show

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

###
# Function
###
def parse():
	print("Entering westside_cc.py")
	url = "https://www.westsidecomedyclub.com/"
	url_cal = "https://www.westsidecomedyclub.com/calendar"
	page = requests.get(url_cal)
	soup = BeautifulSoup(page.content, "html.parser")
	events = soup.find_all("div", class_="day event")

	# Return list
	shows = list()

	# Parsing
	for event in events:
		# Find forward link
		f_route = event.find("a")["href"]
		f_link = url + f_route

		# Find soup 2
		page2 = requests.get(f_link)
		soup2 = BeautifulSoup(page2.content, "html.parser")
		# j = soup2.find("script", type="application/ld+json").contents[0]
		# json_object = json.loads(j)[0]
		event_info = soup2.find("div", class_="col-sm-12 col-sm-offset-0 col-xs-12")
		details = event_info.find("p", class_="event-page-date").text
		dow, month, day, year, dash, time = details.split()[:]
		date_ = f"{calendar[month]}-{day[:1]}-{year}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date_}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find venue
		venue = "West Side CC (UWS)"

		# Find name
		name = soup2.find("span", class_="title")
		print(name)  # unsure if this is accurate, may have to assume it is and hope date filter works
		exit()

		# # Find time & date
		# details = event.find("li", class_="scheduled").text
		# fields = details.strip().split()
		# dow, month, num, time = fields[:]
		# number = "".join([x for x in num if x.isnumeric()])
		# date = "{}-{}-{}".format(calendar[month], number.zfill(2), yr)
		
		# # Find datetime
		# format_date = '%m-%d-%Y-%I:%M%p'
		# datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# # Find name
		# d2 = event.find("li", class_="scheduled-name")
		# name = d2.text

		# # Find price
		# tag = d2.find("a", href=True)["href"]
		# forward_link = "https://www.eastvillecomedy.com"+tag
		# page2 = requests.get(forward_link)
		# soup2 = BeautifulSoup(page2.content, "html.parser")
		# ticket = soup2.find("div", class_="ticket-info-container")
		# words = ["General", "Audience"]
		# price = None
		# if ticket and any(word in words for word in ticket.text.split()):
		# 	price = ticket.text.split()[-1].lstrip("$")
		# else:
		# 	price = "N/A"

		# # Find lineup
		# lineup = list()
		# comedian_containers = soup2.find_all("div", class_="col-sm-2 col-xs-6 text-center comedian-image-container")
		# if comedian_containers:
		# 	for entry in comedian_containers:
		# 		comedian = entry.find("p", class_="comedian-name").text
		# 		lineup.append(comedian)

		# Build show object
		# show = Show(
		# 		name=name,
		# 		date=date,
		# 		time=time,
		# 		datetime_=datetime_,
		# 		price=price,
		# 		venue="Eastville Comedy Club",
		# 		twodrinkmin=False,
		# 		lineup=lineup
		# 	)
		# shows.append(show)
	# return(shows)
	exit()