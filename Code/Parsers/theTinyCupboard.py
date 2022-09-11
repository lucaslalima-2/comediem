"""
The following function parses https://thetinycupboard.com/events/
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/10/2022

Notes:
	- Lineups not provided by website
"""

import requests, re
from urllib.request import Request, urlopen
from bs4 import BeautifulSoup
from Classes.Show import Show
from datetime import datetime

# Global variables
yr = 2022

# Function
def parse():
	url = "https://thetinycupboard.com/events/"

	header = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.12; rv:55.0) Gecko/20100101 Firefox/55.0',
 	}

	page = requests.get(url, headers=header)
	soup = BeautifulSoup(page.content,  "html.parser")
	allow = ["h2"] # workaround for dense HTML parse
	text = [t for t in soup.find_all(text=True) if t.parent.name in allow]
	
	# How you print out soup of TinyCupboard website
	# out = open("out.html", "wb")
	# out.truncate()
	# out.write(soup.prettify("UTF-8"))

	# Return object
	shows = list()

	# Need to retain some variables across loops
	date = None

	# Parsing HTML
	for entry in text:
		if re.findall("/", entry): # date
			date = "".join([x for x in entry.split() if "/" in x])
			month, day = date.split("/")
			date = f"{month.zfill(2)}-{day.zfill(2)}-{yr}"
			headline = True
		else:
			headline = False

		if headline: continue

		# Find time
		if re.findall("[AP][M]", entry):
			time = "".join([x for x in entry.upper().split() if re.findall(":..[AP][M]", x)])
			time = time.rstrip(":") # Quick fix for web designer sloppy input

		# Find price
		if re.findall("\$", entry):
			price = [x.rstrip(":") for x in entry.split() if re.findall("\$", x)]

		# Find name
		if re.findall(": ", entry):
			name = entry.split(": ")[-1].lstrip()
		else:
			name = re.split("[AP][M]", entry.upper())[-1].lstrip()

		# Price Correction; all open mics are FREE at Tiny Cupboard
		if "OPEN MIC" in name.upper():
			price = "FREE"

		# Find datetime_
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Build show
		show = Show(
			name=name,
			date=date,
			time=time,
			datetime_=datetime_,
			price=price,
			lineup=None,
			twodrinkmin=False,
			venue="The Tiny Cupboard")
		shows.append(show)
	return shows