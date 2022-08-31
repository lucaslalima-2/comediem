"""
The following function parses https://www.broadwaycomedyclub.com/calendar
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/21/2022
"""

import requests, re, json
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from Classes.Show import Show

###
# Global Variables
###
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
	url = "https://www.broadwaycomedyclub.com/calendar"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# container = soup.find_all("section", class_="shows-container row")
	events = soup.find_all("div", class_="row upcoming-container-list")
	for event in events:
		# Find lineup
		forward_tag = event.find("a", href=True)["href"] # /events/lmao-improv-comedy-show-2022-08-21150000
		forward_link = "https://www.broadwaycomedyclub.com/"+forward_tag
		page2 = requests.get(forward_link)
		soup2 = BeautifulSoup(page2.content, "html.parser")
		desc = soup2.find("div", class_="description event-page-description").text.strip().split(".")
		phrase = "Tonight's guests include" 

		lineup=list()
		comedians = soup2.find_all("p", class_="comedian-name")
		if comedians:
			for c in comedians:
				lineup.append(c.text.title())

		# Find price		
		# p = soup2.find("div", class_="col-sm-5 mobile-ticket-modal").text.strip().split()
		# price = p[p.index("Admission:")+1].lstrip("$")
		j = soup2.find("script", type="application/ld+json").contents[0]
		json_object = json.loads(j)[0]
		price = json_object["offers"]["price"]

		# Find name
		name = soup2.find("h1" ,class_="header set-border-bottom event-page-title").text

		# Find date, time
		fields = event.find("li", class_="scheduled").text.split()
		num = fields[2]
		for i in reversed(range(len(fields[2]))):
			if not num[i].isdigit():
				num = num[:-1]
		date = "{}-{}-{}".format(calendar[fields[1]], num.zfill(2), yr)
		time = fields[3]

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)
		
		# Find room
		room = " ".join(fields[-2:])

		show = Show(
			name=name,
			date=date,
			time=time,
			datetime_=datetime_,
			price=price,
			venue="Broadway Comedy Club - " + room,
			twodrinkmin=True,
			lineup=lineup
		)
		shows.append(show)
	return(shows)