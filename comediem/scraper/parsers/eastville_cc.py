"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

# Imported libraries
import requests, re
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

year = 2023

# Removes comedians from name
def groom(name, lineup):
	# Removes comedians from show name
	name_fields = [c for c in name.split(",") if c.strip() not in lineup]
	if not name_fields: name = "Headliner Show"
	# Exceptions
	name = "Penthouse" if "PENTHOUSE COMEDY" in name.upper() else name
	name = "Laughing Buddha Open Mic" if "LAUGHING BUDDHA" in name.upper() else name
	return name

# Parse function
def parse():
	print("Entering eastville_cc.py")
	url = "https://www.eastvillecomedy.com/calendar"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")
	events = soup.find_all("div", class_="row upcoming-container-list")
	events = events[:12] # Most shows in a day

	# Return list
	shows = list()

	for event in events:
		# Find time & date
		details = event.find("li", class_="scheduled").text
		fields = details.strip().split()
		dow, month, num, time = fields[:]
		number = "".join([x for x in num if x.isnumeric()])
		date = "{}-{}-{}".format(calendar[month], number.zfill(2), year)
		
		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)
		
		# Formats time for json
		if time[0] == "0": time = time[1:]
		t, pm = time[:-2], time[-2:]
		time = t+" "+pm

		# Find DOW
		day_of_week = dow

		# Find month_day
		month_abr = month_map[calendar[month]]
		month_day = f"{month_abr} {num}"

		# Find name
		d2 = event.find("li", class_="scheduled-name")
		name = d2.text

		# Find price
		tag = d2.find("a", href=True)["href"]
		forward_link = "https://www.eastvillecomedy.com"+tag
		page2 = requests.get(forward_link)
		soup2 = BeautifulSoup(page2.content, "html.parser")
		# ticket = soup2.find("div", class_="ticket-info-container")
		ticket = soup2.find("div", class_="ticket--item")
		words = ["General", "Audience"]
		price = None
		if ticket and any(word in words for word in ticket.text.split()):
			price = int(float([x for x in ticket.text.split() if "$" in x][0].lstrip("$")))
		else:
			price = None

		# Find lineup
		lineup = list()
		comedian_containers = list()
		comedian_containers += soup2.find_all("div", class_="col-sm-2 col-xs-6 text-center comedian-image-container")
		comedian_containers += soup2.find_all("div", class_="col-sm-2 col-xs-4 comedian-image-container")
		if comedian_containers:
			for entry in comedian_containers:
				comedian = entry.find("p", class_="comedian-name").text
				lineup.append(comedian)

		# Grooms name
		name = groom(name, lineup)

		# Build show object
		show = Show(
			address="487 Atlantic Ave, Brooklyn, NY 11217",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			neighborhood="Boerum Hill",
			price=price,
			time=time,
			two_drink_min=False,
			tickets_link=forward_link,
			venue="Eastville Comedy Club"
		)
		shows.append(show)
	return(shows)