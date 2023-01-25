"""
The following function parses https://thetinycupboard.com/events/
Notes:
	- Lineups not provided by website
"""

# Imported libaries
import requests, re
from bs4 import BeautifulSoup
from datetime import datetime
from comediem.classes.show import Show

# Global variables
month_map = {
	"1":"Jan.",
	"2":"Feb.",
	"3":"Mar.",
	"4":"Apr.",
	"5":"May",
	"6":"Jun.",
	"7":"Jul.",
	"8":"Aug.",
	"9":"Sept.",
	"10":"Oct.",
	"11":"Nov.",
	"12":"Dec."
}

year = 2023

# Parse function
def parse():
	print("Entering tiny_cupboard.py")
	url = "https://thetinycupboard.com/events/"

	header = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.12; rv:55.0) Gecko/20100101 Firefox/55.0',
 	}

	page = requests.get(url, headers=header)
	soup = BeautifulSoup(page.content,  "html.parser")
	allow = ["h2"] # workaround for dense HTML parse
	text = [t for t in soup.find_all(text=True) if t.parent.name in allow]
	
	# How you print out soup of TinyCupboard website
	out = open("out.html", "wb")
	out.truncate()
	out.write(soup.prettify("UTF-8"))
	# exit()

	# Return object
	shows = list()

	# Need to retain some variables across loops
	date = None

	# Parsing HTML
	for entry in text:
		# Find date in headline section
		if re.findall("/", entry):
			date = "".join([x for x in entry.split() if "/" in x])
			month, day = date.split("/")

			# Find month_day
			month_abr = month_map[month]
			tag = day[-1]
			if tag == "1" and day != "11": tag = "st"
			elif tag == "2" and day != "12": tag = "nd"
			elif tag == "3" and day != "13": tag = "rd"
			else: tag = "th"
			month_day = f"{month_abr} {day}{tag}"

			date = f"{month.zfill(2)}-{day.zfill(2)}-{year}"
			headline = True
		else:
			headline = False

		# Headline catch
		if headline or "NY Comedy Festival" in entry: continue

		# Find time
		if re.findall("[AP][M]", entry):
			time = "".join([x for x in entry.upper().split() if re.findall(":..[AP][M]", x)])
			time = time.rstrip(":") # Quick fix for web designer sloppy input
			t, ampm = time[:-2], time[-2:]
			time = f"{t} {ampm}"

		# Find name
		if re.findall(": ", entry):
			name = entry.split(": ")[-1].lstrip()
		else:
			name = re.split("[AP][M]", entry.upper())[-1].lstrip()
		# Truncate name
		if "HOUSE SHOW" in name.upper(): name = "House Show"
		if "STAND-UP" in name.upper(): name = name.upper().split("STAND-UP")[0]
		if "STAND" in name.upper(): name = name.upper().split("STAND")[0]
		if "THE LATE NIGHT" in name.upper(): name = "The Late Night"
			
		# Find price, take first price in list
		if re.findall("\$", entry):
			price = [x.rstrip(":").lstrip("$") for x in entry.split() if re.findall("\$", x)][0]

		# Price Correction; all open mics are FREE at Tiny Cupboard
		if "OPEN MIC" in name.upper():
			price = "FREE"

		# Find datetime_
		format_date = '%m-%d-%Y-%I:%M %p'

		# Mistake date by website person
		if date == "11-31-2022": date = "12-01-2022"
		if not time.strip(): continue
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Build Show() obj
		show = Show(
			address="10 Cooper St, Brooklyn, NY 11207",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			month_day=month_day,
			name=name,
			neighborhood="Bushwick",
			price=price,
			tickets_link="https://thetinycupboard.com/events/",
			time=time,
			two_drink_min=False,
			venue="The Tiny Cupboard")
		shows.append(show)
	return shows