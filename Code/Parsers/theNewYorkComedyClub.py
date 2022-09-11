"""
The following function parses https://newyorkcomedyclub.com/calendar
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/13/2022
"""
import requests, json, re
from bs4 import BeautifulSoup
from Classes.Show import Show
from datetime import datetime

###
# Global Variables
###
calendar = {
	"Jan":"01",
	"Feb":"02",
	"Mar":"03",
	"Apr":"04",
	"May":"05",
	"Jun":"06",
	"Jul":"07",
	"Aug":"08",
	"Sep":"09",
	"Oct":"10",
	"Nov":"11",
	"Dec":"12"
}

yr = 2022

###
# Analyze Function
###
def analyze(events):
	shows = list() # Return list
	for event in events:
		# Find name
		name = event.find("li", class_="scheduled-name").text.strip()
		
		# Find date & time
		details = event.find("ul", class_="list-unstyled text-center event-date-ul").text.split()
		day, month, num, time, = details[:]
		number = "".join([char for char in num if char.isnumeric()])
		date = f"{calendar[month]}-{number.zfill(2)}-{yr}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find venue
		if event.find("li", class_="scheduled-venue visible-xs midtown customs"):
			venue = "New York Comedy Club: "+ event.find("li", class_="scheduled-venue visible-xs midtown customs").text
		elif event.find("li", class_="scheduled-venue visible-xs east-village customs"):
			venue = "New York Comedy Club: "+ event.find("li", class_="scheduled-venue visible-xs east-village customs").text
		else:
			print("[E- theNewYorkComedyClub.parse()]: Couldn't find venue name.")

		# Find price
		event_page = requests.get("https://newyorkcomedyclub.com"+event.find("a", href=True)["href"])
		event_soup = BeautifulSoup(event_page.content, "html.parser")
		try:
			price = event_soup.find_all("span", class_="ticket-price original")[0].text
		except IndexError:
			script = event_soup.find("script", type="application/ld+json")
			json_object = json.loads(script.contents[0])[0]
			price = json_object["offers"]["price"]
		
		# Find lineup
		featuring = event_soup.find_all("p", class_="comedian-name")
		lineup = [c.text for c in featuring]

		show = Show(
			name=name,
			date=date,
			datetime_=datetime_,
			lineup=lineup,
			price=price,
			time=time,
			twodrinkmin=True,
			venue=venue
		)
		shows.append(show)
	return shows

###
# Function
###
def parse():
	url = "https://newyorkcomedyclub.com/calendar"
	page = requests.get(url)
	global soup
	soup = BeautifulSoup(page.content, "html.parser")

 	# Return variable
	shows = list()

	# First event parse
	first_event = soup.find_all("div", class_="row upcoming-container-list item_even item_first")
	shows += analyze(first_event)

	# Even event parse
	even_events = soup.find_all("div", class_="row upcoming-container-list item_even")
	shows += analyze(even_events)
	
	# Odd event parse
	odd_events = soup.find_all("div", class_="row upcoming-container-list")
	shows += analyze(odd_events)

	return shows
