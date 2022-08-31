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
import requests, re
from bs4 import BeautifulSoup
from datetime import datetime
from Classes.Show import Show

###
# Global Variables
###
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
	"Sep":"09",
	"Sept":"09",
	"September":"09",
	"Oct":"10",
	"October":"10",
	"Nov":"11",
	"November":"11",
	"Dec":"12",
	"December":"12"
}

yr = 2022

###
# Function
###
def parse():
	url = "https://www.oldmanhustle.com/bkcomedyclub"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")
	
	# How you print out soup of TinyCupboard website
	# out = open("soup_BrooklynComedyClub.html", "wb")
	# out.truncate()
	# out.write(soup.prettify("UTF-8"))
	# exit()

	# Return list
	shows = list()

	# Parse for events
	# events = soup.find_all("div", class_="eventlist-column-info")
	events = soup.find_all("article", class_="eventlist-event eventlist-event--upcoming eventlist-event--hasimg eventlist-hasimg")
	for event in events:
		# Find name
		name = event.find("h1", class_="eventlist-title").text

		# Find date
		d = event.find("time", class_="event-date")
		date = "{}-{}-{}".format(calendar[d.text.split()[1]], d.text.split()[2].rstrip(","), d.text.split()[3])

		# Find time
		time = event.find("span", class_="event-time-12hr").text

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find lineup & price
		paragraphs = event.find_all("p") # ps: paragraphs
		lineup, price, twodrinkmin = list(), None, False
		for p in paragraphs:
			if "(@" in p.text:
				comedian = " ".join(p.text.lstrip("Host: ").split()[0:2])
				lineup.append(comedian)
			elif "$" in p.text.upper() and price==None:
				price = p.text.split()[0]
			elif "2 Drink Minimum" in p.text:
				twodrinkmin = True
			else:
				pass

		show = Show(
			name=name,
			date=date,
			time=time,
			datetime_=datetime_,
			venue="Brooklyn Comedy Club",
			twodrinkmin=twodrinkmin,
			price="Lookup",
			lineup=list(filter(None, lineup)) # Removes empty ("") entries from list
		)
		shows.append(show)
	return shows