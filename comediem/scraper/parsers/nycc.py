"""
The following function parses https://newyorkcomedyclub.com/calendar
"""

# Imported libraries
from curses.ascii import NL
from hashlib import new
import requests, json, re
from bs4 import BeautifulSoup
from datetime import datetime
from comediem.classes.show import Show

# Global variables
calendar = {
	"Jan":"01",
	"Feb":"02",
	"Mar":"03",
	"Apr":"04",
	"May":"05",
	"Jun":"06",
	"Jul":"07",
	"Aug":"08",
	"Sep":"09",
	"Oct":"10",
	"Nov":"11",
	"Dec":"12"
}

month_map = {
	"Jan":"Jan.",
	"January":"Jan.",
	"February":"Feb.",
	"Feb":"Feb.",
	"March":"Mar.",
	"April":"Apr.",
	"May":"May",
	"June":"Jun.",
	"July":"Jul.",
	"August":"Aug.",
	"Sep":"Sept.",
	"Oct":"Oct.",
	"November":"Nov.",
	"Nov":"Nov.",
	"December":"Dec.",
	"Dec":"Dec."
}

year = 2023

# Home URL
home = "http://www.newyorkcomedyclub.com"

# Groom's name
def groom(name, lineup):
	# name_ = name.upper()
	# if " HEADLINER " in name_: name = re.split("WITH|AT", name_)[1]
	# if "NICE TRY" in name_: name = "Nice Try!"
	# if "ROAST BATTLE" in name_: name = "Roast Battle"
	# if "MATINEE WITH RY DADDY" in name_: name = "RYAN DACALOS' MATINEE"
	# if "AT MIDTOWN" or "AT EAST VILLAGE" in name_: name = name_.split(" AT ")[0]
	# if " PRESENTS " in name_: 
	# 	if len(name) >= 2: name = name_.split(" PRESENTS ")[1]
	# 	else: name = name_.split("PRESENTS")[0]
	# if "WITH" in name_: name = name_.split(" WITH ")[0]

	# Removes comedian names from show name
	name_list = [x.strip() for x in re.split(" at |,", name)]
	new_name = " ".join([word for word in name_list if word.title() not in lineup])
	name = new_name.title()
	return name

# Limits list to 5 entries
def truncate(ls, limit=10):
	if len(ls) >= limit:
		new_ls = ls[:limit]
	else:
		new_ls = ls
	return new_ls

# Analyze function
def analyze(events):
	shows = list() # Return list
	for event in events:
		# Checks for sold out
		if event.find("a", class_="btn btn-default").text == "SOLD OUT":
			sold_out = True
		else:
			sold_out = False

		# Find name
		name = event.find("li", class_="scheduled-name").text.strip()

		# Find date & time
		details = event.find("ul", class_="list-unstyled text-center event-date-ul").text.split()
		day, month, num, time, = details[:]
		number = "".join([char for char in num if char.isnumeric()])
		date = f"{calendar[month]}-{number.zfill(2)}-{year}"

		# Adjusts time
		t0, t1 = time[:-2], time[-2:]
		time = t0+" "+t1

		# Find month_day
		month_abr = month_map[month]
		month_day = f"{month_abr} {num}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)
		time = datetime_.strftime("%-I:%M %p")

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find venue
		venue = "NYCC"
		if event.find("li", class_="scheduled-venue visible-xs midtown customs"):
			# venue = "NYCC "+ event.find"li", class_="scheduled-venue visible-xs midtown customs").text.rstrip()
			address = "241 E 24th St, New York, NY 10010"
			neighborhood = "Midtown"
		elif event.find("li", class_="scheduled-venue visible-xs east-village customs"):
			# venue = "NYCC "+ event.find("li", class_="scheduled-venue visible-xs east-village customs").text.rstrip()
			address = "85 E 4th St, New York, NY 10003"
			neighborhood = "East Village"
		else:
			print("(E: theNewYorkComedyClub.parse()): Couldn't find venue name.")
		# click_through_link = event.find("a")["href"] # Explored bc special event held at Midtown Penthouse
		# ct_page = requests.get(home+click_through_link)
		# ct_soup = BeautifulSoup(ct_page.content, "html.parser")
		# print(ct_soup)
		# exit()


		# Find price
		tickets_link = "https://newyorkcomedyclub.com" + event.find("a", href=True)["href"]
		event_page = requests.get(tickets_link)
		event_soup = BeautifulSoup(event_page.content, "html.parser")
		try:
			price = event_soup.find_all("span", class_="ticket-price original")[0].text.split(".")[0]
		except IndexError:
			print("(W) nycc.parse(): IndexError - \"price\" exception clause.")
			script = event_soup.find("script", type="application/ld+json")
			json_object = json.loads(script.contents[0])[0]
			price = json_object["offers"]["price"].split(".")[0]
		
		# Find lineup
		featuring = event_soup.find_all("p", class_="comedian-name")
		lineup = [c.text.title() for c in featuring]

		# Sets album_recording
		album_recording = True if "ALBUM RECORDING" in name.upper() else False

		# Sets headliner
		headliner = True if "HEADLINER" in name.upper() else False

		# Grooms name
		name = groom(name, lineup) # Grooms name
		if name == "" or name == neighborhood: name = f"{venue} {neighborhood}" # Checks against empty string
		roast_battle = True if name == "Roast Battle" else False

		# Build show obj
		show = Show(
			address=address,
			album_recording=album_recording,
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			headliner=headliner,
			lineup=lineup,
			month_day=month_day,
			neighborhood=neighborhood,
			name=name,
			price=price,
			roast_battle=roast_battle,
			sold_out=sold_out,
			time=time,
			tickets_link=tickets_link,
			two_drink_min=True,
			venue=venue
		)
		shows.append(show)
	return shows

# Parse function
def parse():
	print("Entering nycc.py")
	url = "https://newyorkcomedyclub.com/calendar"
	page = requests.get(url)
	global soup
	soup = BeautifulSoup(page.content, "html.parser")

 	# Return variable
	shows = list()

	# First event parse
	first_event = soup.find_all("div", class_="row upcoming-container-list item_even item_first")
	first = truncate(first_event)
	shows += analyze(first)

	# Even event parse
	even_events = soup.find_all("div", class_="row upcoming-container-list item_even")
	even = truncate(even_events)
	shows += analyze(even)
	
	# Odd event parse
	odd_events = soup.find_all("div", class_="row upcoming-container-list")
	odd = truncate(odd_events)
	shows += analyze(odd)

	return shows
