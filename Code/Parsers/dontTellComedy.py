"""
The following function parses https://www.donttellcomedy.com/cities/nyc/
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/18/2022
"""

import requests, re
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from Classes.Show import Show

###
# Global Variables
###
# today = datetime.now().strftime("%m-%d-%Y") # Date is presumed for this website

yr = 2022

# weekdays = {
# 	0:"Monday",
# 	1:"Tuesday",
# 	2:"Wednesday",
# 	3:"Thursday",
# 	4:"Friday",
# 	5:"Saturday",
# 	6:"Sunday"
# }

# wd_price = {
# 	"Monday":"14.00",
# 	"Tuesday":"14.00",
# 	"Wednesday":"14.00",
# 	"Thursday":"17.00",
# 	"Friday":"25.00",
# 	"Saturday":"25.00",
# 	"Sunday":"17.00"
# }

calendar = {
	"Jan.":"01",
	"Feb.":"02",
	"Mar.":"03",
	"Apr.":"04",
	"May":"05",
	"Jun.":"06",
	"Jul.":"07",
	"Aug.":"08",
	"Sept.":"09",
	"Oct.":"10",
	"Nov.":"11",
	"Dec.":"12"
}

###
# Function
###
def parse():
	url = "https://www.donttellcomedy.com/cities/nyc/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# container = soup.find_all("section", class_="shows-container row")
	events = soup.find_all("div", class_="col-12 col-lg-6 col-xl-4 my-3")
	for event in events:
		# Find venue
		venue = event.find("div", class_="venue-information--name text-white mb-2 lh-regular").text
		
		# Find time
		time = event.find("div", class_="venue-information--time text-white").text
		
		# Find date
		d = event.find("div", class_="venue-information--day text-brand-primary mb-4").text
		date = "{}-{}-{}".format(calendar[d.split()[1]].zfill(2), d.split()[-1].zfill(2), yr)

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		show = Show(
			name="Don't Tell Comedy",
			date=date,
			time=time,
			datetime_=datetime_,
			price="25.00",
			venue=venue,
		)
		shows.append(show)
	return(shows)