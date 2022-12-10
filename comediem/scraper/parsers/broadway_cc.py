"""
The following function parses https://www.broadwaycomedyclub.com/calendar
"""

# Imported libraries
from calendar import monthcalendar
import requests, json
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

yr = 2022

# Groom function
def groom(name):
	name_ = name.upper()
	if "SIGNATURE SHOW" in name_: name = "Signature Show"
	return name

# Parse function
def parse():
	print("Entering broadway_cc.py")
	url = "https://www.broadwaycomedyclub.com/calendar"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	print(soup)
	exit() # start here

	# Return list
	shows = list()

	# container = soup.find_all("section", class_="shows-container row")
	events = soup.find_all("div", class_="row upcoming-container-list")
	events = events[:5]
	for event in events:
		# Find lineup
		forward_tag = event.find("a", href=True)["href"] # /events/lmao-improv-comedy-show-2022-08-21150000
		forward_link = "https://www.broadwaycomedyclub.com/"+forward_tag
		page2 = requests.get(forward_link)
		soup2 = BeautifulSoup(page2.content, "html.parser")
		# desc = soup2.find("div", class_="description event-page-description").text.strip().split(".")
		# phrase = "Tonight's guests include" 

		lineup=list()
		comedians = soup2.find_all("p", class_="comedian-name")
		if comedians:
			for c in comedians:
				lineup.append(c.text.title())

		# Find price		
		# p = soup2.find("div", class_="col-sm-5 mobile-ticket-modal").text.strip().split()
		# price = p[p.index("Admission:")+1].lstrip("$")
		j = soup2.find("script", type="application/ld+json").contents[0]
		json_object = json.loads(j)[0]
		price = str(round(float(json_object["offers"]["price"])))

		# Find name
		name = soup2.find("h1" ,class_="header set-border-bottom event-page-title").text
		name = groom(name)

		# Find date, time
		fields = event.find("li", class_="scheduled").text.split()
		dow, month, num, time = fields[:4]
		for i in reversed(range(len(num))):
			if not num[i].isdigit():
				num = num[:-1]
		# date = "{}-{}-{}".format(calendar[fields[1]], num.zfill(2), yr)
		date = f"{calendar[month]}-{num.zfill(2)}-{yr}"

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)
		time = datetime_.strftime("%-I:%M %p")

		# Find month_day
		month_abr = month_map[calendar[month]]
		month_day = f"{month_abr} {num}"

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.
		
		# Find room
		room = " ".join(fields[-2:])

		show = Show(
			address="318 W 53rd St, New York, NY 10019",
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			price=price,
			tickets_link=forward_link,
			time=time,
			two_drink_min=True,
			venue="Broadway Comedy Club - " + room
		)
		shows.append(show)
	return(shows)