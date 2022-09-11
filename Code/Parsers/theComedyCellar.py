"""
The following function parses https://www.comedycellar.com/line-up/
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/1/2022
"""

import requests, re
from datetime import datetime
from datetime import date
from bs4 import BeautifulSoup
from Classes.Show import Show

###
# Global Variables
###
today = datetime.now().strftime("%m-%d-%Y") # Date is presumed for this website

yr = 2022

weekdays = {
	0:"Monday",
	1:"Tuesday",
	2:"Wednesday",
	3:"Thursday",
	4:"Friday",
	5:"Saturday",
	6:"Sunday"
}

wd_price = {
	"Monday":"14.00",
	"Tuesday":"14.00",
	"Wednesday":"14.00",
	"Thursday":"17.00",
	"Friday":"25.00",
	"Saturday":"25.00",
	"Sunday":"17.00"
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

""" NEED TO DISSECT THIS -- NEED TO DETERMINE THE DATE AND DAY OF WEEK TO FIND PRICE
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

###
# Function
###
def parse(input_date):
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

	# Day of Week Analysis
	weekday_int = date(yr, int(input_date.split("-")[0]), int(input_date.split("-")[1])).weekday()
	weekday = weekdays[weekday_int]

	# Price Analysis
	price = wd_price[weekday]

	# Occasionally used as name of show, list is used to filter
	venues = ["Macdougal Street",
	"MacDougal Street",
	"Village Underground",
	"Fat Black Pussycat Lounge",
	"FBPC"
	]
	
	# Return list
	shows = list()

	for event in events:
		# Raw details
		raw = event.find("h3").text
		trimmed = " ".join(re.split("\s+", raw, flags=re.UNICODE)) # Removes Whitespace
		l = trimmed.split("|")

		# Find time
		time = "".join(l[0].split()[0:2]).upper()

		# Find datetime
		format_date = "%m-%d-%Y-%I:%M%p"
		datetime_ = datetime.strptime(f"{input_date}-{time}", format_date)

		# Find name
		name = l[1].lstrip().rstrip()
		
		# Find venue
		venue = [name if name in venues else "The Comedy Cellar"][0]

		# Find lineup 
		lineup = list()
		comedian_sects = event.find_all("div", class_="comedians") # Returns list of HTML objects
		comedians = comedian_sects[0].find_all("span", class_="comedian-block-desc-name")
		for c in comedians:
			comedian = " ".join(re.split("\s+", c.text, flags=re.UNICODE)).lstrip()
			if "MC for this show: " in comedian:
				comedian = comedian.split("MC for this show: ")[-1]
			lineup.append(comedian)

		# Build show obj
		show = Show(
			name=name,
			time=time,
			date=input_date,
			datetime_=datetime_,
			lineup=lineup,
			venue=venue,
			price=price,
			twodrinkmin=True
			)
		shows.append(show)
	return shows