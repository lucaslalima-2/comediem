"""
The following function parses https://www.comedycellar.com/line-up/
"""

# Imported libraries
import requests, re
from datetime import datetime
from bs4 import BeautifulSoup
from comediem.classes.show import Show

""" 
NEED TO DISSECT THIS -- NEED TO DETERMINE THE DATE AND DAY OF WEEK TO FIND PRICE
There is a two item minimum per person (food or drink, even soft drinks)

Friday and Saturday:
Comedy Cellar 7pm, 8:45pm, 10:45pm, 12:30am Village Underground 6pm, 8pm, 10pm, 11:55pm, Fat Black Pussycat - TWO ROOMS! - 7pm, 7:30pm, 9pm, 9:30pm All Shows $25.00

Monday:
Comedy Cellar 7:30, 9:30, 11:30 Village Underground 8pm, Fat Black Pussycat New Jokes 8:30pm - All Shows $14.00

Tuesday and Wednesday:
Comedy Cellar 7:30, 9:30, 11:30 Village Underground 8pm and 10pm, Fat Black Pussycat 8:30pm - All Shows $14.00

Thursday and Sunday:
Comedy Cellar 7:30, 9:30, 11:30 Village Underground 8pm and 10pm, Fat Black Pussycat - TWO ROOMS - 7pm, 8:30pm, 9pm - All Shows $17.00
"""

# Global Variables
today = datetime.now().strftime("%m-%d-%Y") # Date is assumed for this website

yr = 2022

wd_price = {
	"Monday":"14",
	"Tuesday":"14",
	"Wednesday":"14",
	"Thursday":"17",
	"Friday":"25",
	"Saturday":"25",
	"Sunday":"17"
}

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

# Occasionally used as name of show, list is used to filter
venues = {
	"Macdougal Street": "MacDougal St",
	"MacDougal St": "MacDougal St",
	"Village Underground": "Village Underground",
	"Fat Black Pussycat Lounge": "FBPC Lounge",
	"Fat Black Pussycat Bar": "FBPC Bar",
	"FBPC":"Fat Black Pussycat",
	"Fat Black Pussycat":"Fat Black Pussycat"
}

addresses = {
	"MacDougal St":"117 MacDougal St, New York, NY 10012",
	"Village Underground":"130 W 3rd St, New York, NY 10012",
	"FBPC Lounge":"130 W 3rd St, New York, NY 10012",
	"FBPC Bar":"130 W 3rd St, New York, NY 10012",
	"Fat Black Pussycat":"130 W 3rd St, New York, NY 10012"
}

lineup_pollution = [
	"COMEDIANS FROM THE SETH MEYERS SHOW WITH RYAN REISS"
]

# Parse function
def parse(input_date):
	print("Entering comedy_cellar.py")
	url = "https://www.comedycellar.com/line-up/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# How you print out soup of Comedy Cellar website
	# out = open("out.html", "wb")
	# out.truncate()
	# out.write(soup.prettify("UTF-8"))
	# exit()

	dropdown = soup.find("select", class_="dropkick filter-lineup-shows")
	days = dropdown.find_all("option")
	forwarding_dict = dict()
	for d in days:
		raw = d.text.split()
		num = raw[2].rstrip(",")
		x = f"{calendar[raw[1]]}-{num.zfill(2)}-{raw[3]}"
		forwarding_dict[x] = d["value"].strip()

	# Open forwarding link attached to input_date
	target_link = "https://www.comedycellar.com/line-up/?_date="+forwarding_dict[input_date]
	target_page = requests.get(target_link)
	target_soup = BeautifulSoup(target_page.content, "html.parser")
	events = target_soup.find_all("div", class_="show")

	##### Find prices - using reservations link
	##### Not possible; using a widget you can't parse
	# reservations_link = target_soup.find("a", class_="make-comedy-reservation-link")["href"]
	# reservations_page = requests.get(reservations_link)
	# reservations_soup = BeautifulSoup(reservations_page.content, "html.parser")

	# Return list
	shows = list()

	for event in events:
		# Raw details
		raw = event.find("h3").text
		trimmed = " ".join(re.split("\s+", raw, flags=re.UNICODE)) # Removes Whitespace
		l = trimmed.split("|")

		# Find time
		time = "".join(l[0].split()[0:2]).upper() # Not Working
		hour, meridiem = time[:-2], time[-2:]
		time = hour + " " + meridiem

		# Find datetime
		format_date = "%m-%d-%Y-%I:%M %p"
		datetime_ = datetime.strptime(f"{input_date}-{time}", format_date)

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find month_day
		month, day, year = input_date.split("-")
		day = day.lstrip("0")
		month_abr = month_map[month]
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {day}{tag}"

		# Find price
		price = wd_price[day_of_week]

		# Find name
		name = l[1].lstrip().rstrip()
		# Truncate name
		# if "NEW JOKE NIGHT" in name.upper(): name = "New Joke Night"
		# if "SETH MEYERS" in name.upper(): name = "Seth Meyers Comedians"
		# if " AT " in name.upper(): name = name.upper().split(" AT ")[0].title()	
		# if "AN HOUR WITH" == " ".join(name.split()[:3]).upper(): name = " ".join(name.split()[3:]).title()
		# if "COME TO PAPA LIVE" in name.upper(): name = "Come To Papa"

		# Find address, room, & venue
		address, room = None, None
		for ven in venues: # New Joke Night FBPC, Late Night at the Village Underground, MacDougal Street
			if ven.upper() == name.upper():
				# Set address
				address = addresses[venues[ven]]
				name = venues[ven]
				room = name
		if not address: address = "130 W 3rd St, New York, NY 10012"
		if not room: room = "Unspecified"
		venue = "The Comedy Cellar"
			
		# Find lineup 
		lineup = list()
		comedian_sects = event.find_all("div", class_="comedians") # Returns list of HTML objects
		comedians = comedian_sects[0].find_all("span", class_="comedian-block-desc-name")
		for c in comedians:
			comedian = " ".join(re.split("\s+", c.text, flags=re.UNICODE)).lstrip().rstrip()
			if "MC for this show: " in comedian:
				comedian = comedian.split("MC for this show: ")[-1]
			lineup.append(comedian)

		# Cleans up lineup
		for l in lineup:
			if l.upper() in name.upper() or l.upper() in lineup_pollution:
				lineup.remove(l)

		# Build show obj
		show = Show(
			address=address,
			date=input_date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			neighborhood="Greenwich Village",
			price=price,
			room=room,
			tickets_link="www.comedycellar.com/line-up",
			time=time,
			two_drink_min=True,
			venue=venue,
		)
		shows.append(show)
	return shows