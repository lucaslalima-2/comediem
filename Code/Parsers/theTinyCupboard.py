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

###
# Global variables
###
yr = 2022

###
# Function
###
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

	for entry in text:
		d = re.findall("[0-9][0-9]/[0-9][0-9]|[0-9]/[0-9][0-9]", entry)
		t = re.findall("[0-9]:[0-9][0-9][AP][M]|[0-9][0-9]:[0-9][0-9][AP][M]|[0-9][0-9][ap][m]", entry)
		p = re.findall("[$][0-9][.][0-9]|[$][0-9][0-9]|[$][0-9]", entry)
		n = re.findall(":|\),", entry)
		if d: 
			date = d[0].split("/")[0] + "-" + d[0].split("/")[1] + "-" + str(yr)
			# show.update(date=date)
		if t:
			time = t[0]
			format_date_types = ["%m-%d-%Y-%I:%M%p", "%m-%d-%Y-%I%p"]
			for f in format_date_types:
				try:
					datetime_ = datetime.strptime(f"{date}-{time}", f)
				except:
					pass
					# print(f"(E): Unaccounted for format_date type: {date}-{time}")
		if p: 
			# price=None
			if "$2.5" in p[0]: price="$2.5"
			elif "$2" in p[0]: price="$2" # Accounts for $2 special
			else: price="/".join(p)
			# show.update(price=price)
		if n:
			name = re.split(":|\),|!\)", entry)[-1].lstrip()
			show = Show(
				name=name,
				date=date,
				time=time,
				datetime_=datetime_,
				price=price,
				lineup=None,
				twodrinkmin=False,
				venue="The Tiny Cupboard")
			shows.append(show) # "name" is final field
	return shows