"""
The following function parses https://www.lanterncomedy.com/#shows
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/15/2022
"""
import requests, re, json
from urllib.request import Request, urlopen
from bs4 import BeautifulSoup
from Classes.Show import Show
from datetime import datetime

# # Global Variables
# calendar = {
# 	"January":"01",
# 	"February":"02",
# 	"March":"03",
# 	"April":"04",
# 	"May":"05",
# 	"June":"06",
# 	"July":"07",
# 	"August":"08",
# 	"September":"09",
# 	"October":"10",
# 	"November":"11",
# 	"December":"12"
# }

yr = 2022

###
# Function
###
def parse():
	# url = "https://www.lanterncomedy.com/"
	url = "https://tockify.com/thecomedyshop/agenda" # Found this with INSPECT on url: "https://www.lanterncomedy.com/"
	page = requests.get(url)
	# header = {'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.135 Safari/537.36 Edge/12.246"}
	# req = Request(url, headers=header)
	# page = urlopen(req)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Json has all information relative to the shows
	script = soup.find("script", type="application/ld+json")
	json_object = json.loads(script.contents[0])

	for event in json_object:
		# Finds name
		name = event["name"]
		
		# Find date
		d = event["startDate"].split("T")[0].split("-")
		date = "{}-{}-{}".format(d[1], d[2], d[0])
		hour, mins = event["startDate"].split("T")[1].split(":")[0:2]
		
		# Find time
		time, ampm = None, None
		if int(hour)>12: ampm = "PM"
		else: ampm = "AM"
		hour = int(hour)%12
		time = "{}:{}{}".format(hour, mins, ampm)
		
		# Find datetime
		format_date = "%m-%d-%Y-%I:%M%p"
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Build show obj
		show = Show(name=name,
			date=date,
			time=time,
			datetime_=datetime_,
			venue="The Comedy Shop (Greenwich Village)",
			lineup=None,
			price="Lookup",
			twodrinkmin=True)
		shows.append(show)
	return shows