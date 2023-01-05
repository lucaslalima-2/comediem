"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

# Imported libraries
from cv2 import line
import requests, math
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global variables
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

month_map = {
	"01":"Jan.",
	"02":"Feb.",
	"03":"Mar.",
	"04":"Apr.",
	"05":"May",
	"06":"Jun.",
	"07":"Jul.",
	"08":"Aug.",
	"09":"Sept.",
	"10":"Oct.",
	"11":"Nov.",
	"12":"Dec."
}

# Parse function
def parse():
	print("Entering grisly_pear.py")
	home = "https://www.grislypearstandup.com"
	url = "https://www.grislypearstandup.com/calendar"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")
	events = soup.find_all("div", class_="row upcoming-container-list")

	# Static year variable
	year = 2023

	# Return list
	shows = list()

	# Parse events
	# events = events[:10] # Limit to first 10
	events = events[:20]
	for event in events:
		forward_link = event.find("a", href=True)["href"]
		a_sections = event.find_all("a")
		all_text = list()
		# Gathers loose text
		for a in a_sections:
			body = a.text.split()
			if bool(body)!=False: all_text.append(body)
		# Goes through loose text
		# Date & Time
		dt = all_text[0]
		dow, date, time = dt[:]
		date = f"{date}/{year}"
		format_date = '%m/%d/%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find month_day
		month, day, year = date.split("/")
		month_abr = month_map[month]
		day = day.lstrip("0")
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {day}{tag}"

		# Fix time
		time = time.lstrip("0")
		t, pm = time[:-2], time[-2:]
		time = t+" "+pm

		# Fix date
		d = date.replace("/", "-")
		date = d

		# Find venue
		venue = event.find("li", class_="featured-event-address").text.strip()
		#venue = "The Grisly Pear - Midtown" if "MIDTOWN" in venue.upper() else "The Grisly Pear - Gren. Vil."
		neighborhood = "Midtown" if "Midtown" in venue else "Greenwich Village"
		address = "243 W 54th St, New York, NY 10019" if neighborhood == "Midtown" else "107 MacDougal St, New York, NY 10012"

		# Lineup
		# lineup = " ".join(all_text[2])
		# lineup = [x.lstrip() for x in lineup.split(",")]

		# Forward link
		forward_url = home + forward_link
		page2 = requests.get(forward_url)
		soup2 = BeautifulSoup(page2.content, "html.parser")

		# Checks if show is active
		info = soup2.find("div", class_="row upcoming-3-shows")
		if info:
			if "Ticket sales have ended." in info.text: continue
		else:
			pass

		ended = soup2.find("div", class_="sales-ended")
		if ended: continue

		# Find lineup
		# lineup_container = soup2.find("div", class_="row event-comedians-container")
		lineup = list()
		ps = soup2.find_all("p", class_="comedian-name")
		for p in ps: lineup.append(p.text)

		# Find price
		price_section = soup2.find("div", class_="event-ticket-type col-sm-10 col-xs-9")
		price = price_section.find("span", class_="ticket-price original").text
		price = str(math.ceil(float(price)))

		# Build show obj
		show = Show(
			address=address,
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name="Headliner Show",
			neighborhood=neighborhood,
			price=price,
			tickets_link=forward_url,
			time=time,
			two_drink_min=True,
			venue="The Grisly Pear"
		)
		shows.append(show)
	return shows