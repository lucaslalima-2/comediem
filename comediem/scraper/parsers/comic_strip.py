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

month_abr = {
	"January": "Jan.",
	"February": "Feb.",
	"March": "Mar.",
	"April": "Apr.",
	"May":"May",
	"June":"Jun.",
	"July":"Jul.",
	"August":"Aug.",
	"September":"Sept.",
	"October":"Oct.",
	"November":"Nov.",
	"December":"Dec."
}

# Parse function
def parse():
	print("Entering comedy_strip.py")
	url_cal = "https://comicstriplive.com/schedule/"
	page = requests.get(url_cal)
	soup = BeautifulSoup(page.content, "html.parser")
	events = soup.find_all("div", class_="col-lg-4 col-md-6 col-sm-6 col-xs-12 eq-blocks")

	# Return list
	shows = list()

	# Parsing
	for event in events:
		details = event.find("h4", class_="date-time").text.split()
		dow, month, d, time = details[0], details[2], details[3].split("/"), " ".join(details[4:]).upper()
		date_ = f"{d[0]}-{d[1].zfill(2)}-20{d[2]}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date_}-{time}", format_date)
		
		# Build month day
		day = d[1]
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr[month]} {day}{tag}"

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find name
		name = "The Comic Strip"

		# Find lineup
		##### Old
		# l: str = event.find("h3").text.split()
		# index = [idx for idx, string in enumerate(l) if any(letter.isdigit() for letter in string)]
		# lineup = [x.strip() for x in " ".join(l[index[-1]+1:]).split(",")]
		####
		lineup = re.split(",|\),|\) ", event.find("h3").text)

		# Find tickets_link
		tickets_link = event.find("a")["href"]
	
		# Build show object
		show = Show(
			address="1568 2nd Ave, New York, NY 10028",
			name=name,
			date=date_,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			neighborhood="Upper East Side",
			time=time,
			tickets_link=tickets_link,
			two_drink_min=True,
			price="23",
			venue="The Comic Strip (UES)"
		)
		shows.append(show)
	return shows