"""
The following function parses https://www.donttellcomedy.com/cities/nyc/
"""

# Imported libraries
from doctest import OPTIONFLAGS_BY_NAME
from turtle import forward
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

# Global Variables
year = 2023

calendar = {
	"Jan.":"01",
	"Feb.":"02",
	"Mar.":"03",
	"March":"03",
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

# Function
def parse():
	print("Entering dont_tell.py")
	url = "https://www.donttellcomedy.com/cities/nyc/"
	home = "https://www.donttellcomedy.com"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# container = soup.find_all("section", class_="shows-container row")
	events = soup.find_all("div", class_="col-12 col-lg-6 col-xl-4 my-3")
	for event in events:
		# Find venue
		neighborhood = event.find("div", class_="venue-information--name text-white mb-2 lh-regular").text.split()[0]
		
		# Find time
		time = event.find("div", class_="venue-information--time text-white").text
		
		# Find date
		d = event.find("div", class_="venue-information--day text-brand-primary mb-4").text
		date = "{}-{}-{}".format(calendar[d.split()[1]].zfill(2), d.split()[-1].zfill(2), year)

		# Find month_day
		month, day = date.split("-")[:2]
		month_abr = month_map[month]
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		day = day.lstrip("0")
		month_day = f"{month_abr} {day}{tag}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find price
		foward_link = event.find("a", href=True)["href"]
		forward_url = home + foward_link
		show_page = requests.get(forward_url)
		show_page_soup = BeautifulSoup(show_page.content, "html.parser")
		checkout_obj = show_page_soup.find("div", class_="checkout my-4 my-lg-5")
		
		# Finds if show is sold out
		sold_out_sect = checkout_obj.find("h2", class_="text-brand-primary text-uppercase font-weight-bold mb-4")
		if hasattr(sold_out_sect, "text"):
			sold_out = True
		else:
			sold_out = False

		# Finds price if exists
		if not sold_out:
			options = checkout_obj.findAll("option")
			for o in options:
				try: price = o["data-price"].split(".")[0]
				except: pass
		else:
			price = 0
		
		# Build show obj
		show = Show(
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			month_day=month_day,
			name="Don't Tell",
			neighborhood=neighborhood,
			price=price,
			secret_lineup=True,
			tickets_link=forward_url,
			time=time,
			venue="Unspecified",
		)
		shows.append(show)
	return(shows)