"""
The following function parses https://www.carolines.com/shows/

Notes:
	Carolines uses ticketWeb Service to deliver tickets. I struggled trying to
	scrape ticketWeb. "html.parser" doesn't work with requests perhaps?
	The price is difficult to deduce from the scraping. Also, line up is no provided
	by the site. I do not want to parse descriptions for names. Too much guessing involved.
"""

# Imported libraries
from urllib.request import Request, urlopen
import requests
from bs4 import BeautifulSoup
from comediem.classes.show import Show
from datetime import datetime

# Global variables
calendar = {
	"January":"01",
	"February":"02",
	"March":"03",
	"April":"04",
	"May":"05",
	"June":"06",
	"July":"07",
	"August":"08",
	"September":"09",
	"October":"10",
	"November":"11",
	"December":"12"
}

month_map = {
	"January":"Jan.",
	"February":"Feb.",
	"March":"Mar.",
	"April":"Apr.",
	"May":"May",
	"June":"Jun.",
	"July":"Jul.",
	"August":"Aug.",
	"September":"Sept.",
	"October":"Oct.",
	"November":"Nov.",
	"December":"Dec."
}

year = 2023

# Parse function
def parse():
	print("Entering carolines.py")
	url = "https://www.carolines.com/shows/"
	header = {'User-Agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/42.0.2311.135 Safari/537.36 Edge/12.246"}
	req = Request(url, headers=header)
	page = urlopen(req)
	soup = BeautifulSoup(page,  "html.parser")

	shows = list()
	events = soup.find_all("div", class_="section-show")
	for event in events:
		# Find time & date
		fields = event.find("p").text.split()
		month, num, time = fields[1], fields[2], fields[4]
		date = f"{calendar[month]}-{num}-{year}"
		# Fix time for json
		t, pm = time[:-2], time[-2:]
		time = t+" "+pm

		# Find month_day
		month_abr = month_map[month]
		tag = num[-1]
		if tag == "1" and num != "11": tag = "st"
		elif tag == "2" and num != "12": tag = "nd"
		elif tag == "3" and num != "13": tag = "rd"
		else: tag = "th"
		num = num.lstrip("0")
		month_day = f"{month_abr} {num}{tag}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find name
		name = event.find("h2").text

		# Find tickets_link

		if not event.find("a", class_="btn btn--normal btn--white"):
			tickets_link = None # Sometmies htey have private events
		else:
			tickets_link = event.find("a", class_="btn btn--normal btn--white")["href"]

		####################### ticketWeb blocks scraping
		# Find price thru more_info -> showtime_buttons (blue)
		# links = event.find_all("a", href=True)
		# more_info_link = links[-1] # MORE INFO link has all times associated with the event
		# assert more_info_link.text == "MORE INFO"
		# mi_link = more_info_link["href"]
		# mi_request = Request(mi_link, headers=header)
		# mi_page = urlopen(mi_request)
		# mi_soup = BeautifulSoup(mi_page, "html.parser")
		# showtime_section= mi_soup.find("div", class_="section-times")
		# showtime_buttons = showtime_section.find_all("a", class_="btn btn--extra-small")
		# prices = list()
		# for t in showtime_buttons:
		# 	t_link = t["href"]
		# 	# t_req = Request(t_link, headers=header)
		# 	t_page = requests.get(t_link, headers=header)
		# 	# try: # Catches expired links
		# 	t_soup = BeautifulSoup(t_page.text, "html.parser")
		# 	if "506" in t_soup.title.text:
		# 		continue # Expired page
		# 	# try:
		# 		# <something>
		# 	# except urllib.error.HTTPError as err:
		# 	# 	rc = err.code
		# 	# 	continue
		###################### 	

		# Build Show() obj
		show = Show(
			address="1626 Broadway, New York, NY 10019",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			month_day=month_day,
			name=name,
			neighborhood="Times Square",
			price=None,
			time=time,
			two_drink_min=True,
			tickets_link=tickets_link,
			venue="Carolines On Broadway"
		)
		shows.append(show)
	return shows