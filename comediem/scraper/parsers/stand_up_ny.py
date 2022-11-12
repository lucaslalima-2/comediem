"""
The following function parses https://newyorkcomedyclub.com/calendar
Returns a list of show objects.
Last worked on: 09/16/2022
"""

# Imported libaries
from cgi import print_exception
from colorsys import TWO_THIRD
import requests, re, os, math
from bs4 import BeautifulSoup
from datetime import datetime
import easyocr
from comediem.classes.show import Show

# Global variables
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

# Parses Stand Up NY flyer for lineup
def parse_img_for_lineup(event, reader, name):
	if "Showcase" in name: # Showcase Post
		img_wrapper = event.find("div", class_="tribe-events-calendar-month__calendar-event-featured-image-wrapper")
		img_link = img_wrapper.find("img", class_="tribe-events-calendar-month__calendar-event-featured-image")["src"]
		
		# Some images are .gif, need to skip those
		try:
			img_data = requests.get(img_link).content
		except:
			print("(E):stand_up_ny.py: Could not prosses img_link")
			return None

		# Saves img as "./temp/temp.jpg"
		with open('./temp/temp.jpg', 'wb') as handler:
			handler.write(img_data)
		img_txt = reader.readtext("./temp/temp.jpg", detail=0)
		if "NETFLIX" in img_txt: # Need to avoid this general graphic
			return None
		try:
			start_ind = [img_txt.index(x) for x in img_txt[8:] if not x.islower() and not x.isupper()][0] # 8 is a guess for start of desired text
			if "STAND UP [ NY" in img_txt:
				end_ind = img_txt.index("STAND UP [ NY")
				return [x for x in img_txt[start_ind:end_ind] if x.isupper()]
			else:
				return None
		except IndexError:
			os.remove("./temp/temp.jpg")
			return None
	else:
		return None

# Grooms lineup found from easyocr (which is shaky at best)
def groom(lineup):
	# Removes unwanted strings from lineup list
	unwanted_strings = ["ABC", 
	"TBD",
	"THE LATE LATE SHOW",
	"ND",
	"NY", 
	"K", 
	"NI",
	"NBC"]
	lineup = [x for x in lineup if x not in unwanted_strings]
	return lineup

# Grooms name
# "friday night showcase (11/4 ~ 8pm)" --> "friday night showcase"
def name_groom(name):
	u = name.upper()
	if "SHOWCASE" in u: name = name.split("(")[0].strip()
	return name

# Parse function
def parse():
	print("Entering stand_up_ny.py")
	url = "https://www.standupny.com/shows/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Build ocr reader
	reader = easyocr.Reader(lang_list=["en"])

	# Parse for events
	calendar = soup.find_all("div", class_="tribe-events-calendar-month__events")

	# Square on calendar page , representing a single day w/ events
	for square in calendar:
		article = square.find_all("article") # Targeted html section
		if article:
			events = article[:]
		else:
			continue

		for event in events:
			# Find name
			n = event.find("h3", class_="tribe-events-calendar-month__calendar-event-title tribe-common-h8 tribe-common-h--alt")		
			name = n.text.strip() if hasattr(n, "text") else None
			if not name: continue
			else: name = name_groom(name)

			# Find tickets_link
			tickets_link = n.find("a")["href"]

			# Find time
			time_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-datetime")
			t0 = time_data.find("time")["datetime"]
			t1 = datetime.strptime(t0, "%H:%M")
			time = t1.strftime("%-I:%M %p")

			# Find date
			date_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-tooltip-datetime")
			d = date_data.find("time")["datetime"].split("-")
			date = f"{d[1]}-{d[2]}-{d[0]}"

			# Build datetime
			format_date = '%m-%d-%Y-%I:%M %p'
			datetime_ = datetime.strptime(f"{date}-{time}", format_date)

			# Find month_day
			month, day, yr = date.split("-")[:]
			month_abr = month_map[month]
			tag = day[-1]
			if tag == "1" and day != "11": tag = "st"
			elif tag == "2" and day != "12": tag = "nd"
			elif tag == "3" and day != "13": tag = "rd"
			else: tag = "th"
			day = day.lstrip("0")
			month_day = f"{month_abr} {day}{tag}"

			# Find DOW
			day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

			# Find lineup via most popular image
			lineup = parse_img_for_lineup(event, reader, name)
			if lineup: lineup = groom(lineup) # Grooms lineup 
			if lineup==None: lineup = []

			# Find price
			p = event.find("span", class_="tribe-events-c-small-cta__price")
			if hasattr(p, "text"):
				price = [re.sub("\s", "", e) for e in p.text.split("–")]
				price = [x.lstrip("$") for x in price]
			else:
				price = None
			# price = p.text.strip().lstrip("$").split("–") if hasattr(p, "text") else None

			if price:
				if isinstance(price, list):
					if price[0] == "Free":
						price = "0"
					else:
						price = int(math.ceil(float(price[0])))
			if "MOB" in name:
				price = 0

			# Build show obj
			show = Show(
				date=date,
				datetime_=datetime_,
				day_of_week=day_of_week,
				lineup=lineup, 
				month_day=month_day,
				name=name,
				price=price,
				tickets_link=tickets_link,
				time=time,
				two_drink_min=True,
				venue="Stand Up NY (UWS)",
			)
			shows.append(show)
	return shows
