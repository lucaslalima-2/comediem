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
	events = soup.find_all("div", class_="eventlist-column-info")
	for event in events:
		ps = event.find_all("p") # ps: paragraphs
		name, time, date, lineup, tdm = None, None, None, list(), None
		for e in range(len(ps)): # e: entry
			if e==0: # Time
				if "Showtime:" in ps[e].text:
					time = ps[e].text.split()[ps[e].text.split().index("Showtime:")+1]
			elif e!=len(ps)-1: # comedians' text
				if "Host" in ps[e].text:
					host = " ".join(ps[e].text.replace("Host","").replace(":","").split()[0:2] ).strip()
					lineup.append(host)
				elif "Featuring:" in ps[e].text:
					pass
				else:
						lineup.append(ps[e].text.split("(")[0].strip())
			else: #e==len(ps):
				if "2 Drink Minimum" in ps[e].text:
					tdm = True
				else:
					tdm = False
		d = event.find("time", class_="event-date")
		date = "{}-{}-{}".format(calendar[d.text.split()[1]], d.text.split()[2].rstrip(","), d.text.split()[3])
		name = event.find("h1", class_="eventlist-title").text

		show = Show(
			name=name,
			date=date,
			time=time,
			venue="Brooklyn Comedy Club",
			twodrinkmin=tdm,
			price="Lookup",
			lineup=list(filter(None, lineup)) # Removes empty ("") entries from list
		)
		shows.append(show)
	return shows