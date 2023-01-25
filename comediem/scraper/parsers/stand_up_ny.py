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

# Parses Stand Up NY flyer for lineup
def parse_img_for_lineup(event, reader, name):
	targets = ["Showcase", "Donat", "in Times Square"]
	if any(t in name for t in targets): # Showcase Post
		img_wrapper = event.find("div", class_="tribe-events-calendar-month__calendar-event-featured-image-wrapper")
		# img_link = img_wrapper.find("img", class_="tribe-events-calendar-month__calendar-event-featured-image")["src"]
		srcset = img_wrapper.find("img", class_="tribe-events-calendar-month__calendar-event-featured-image")["srcset"].split()[-2]

		# Some images are .gif, need to skip those
		try:
			img_data = requests.get(srcset).content
		except:
			print("(E):stand_up_ny.py: Could not prosses img_link")
			return None
		
		# Showcase image parser
		if "Showcase" in name:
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
					lineup = [x for x in img_txt[start_ind:end_ind] if x.isupper()]
					return lineup
				else:
					return None
			except IndexError:
				os.remove("./temp/temp.jpg")
				print("(E): parse_img_for_lineup: IndexError.")
				return None
		
		# Stand Up NY in Times Square image parser
		if "in Times Square" in name:
			# Saves img as "./temp/temp.jpg"
			with open('./temp/temp.jpg', 'wb') as handler:
				handler.write(img_data)
			img_txt = reader.readtext("./temp/temp.jpg", detail=0)
			img_text_upper = [x.upper() for x in img_txt]
			start_ind, end_ind = img_text_upper.index("MARRIOTT"), img_text_upper.index("COMEDY")
			lineup = img_text_upper[start_ind+1:end_ind]
			return lineup
	return None #else case

# Grooms lineup found from easyocr (which is shaky at best)
def groom(lineup):
	# Removes unwanted strings from lineup list
	unwanted_strings = [
		"ABC", 
		"TBD",
		"THE LATE LATE SHOW",
		"ND",
		"NY", 
		"K", 
		"NI",
		"NBC",
		"MTV"
	]
	lineup = [x for x in lineup if x not in unwanted_strings]
	return lineup

# Grooms name
# "friday night showcase (11/4 ~ 8pm)" --> "friday night showcase"
def name_groom(name):
	u = name.upper()
	if "SHOWCASE" in u: name = name.split("(")[0].strip()
	return name

# Parse function
def parse(target_date):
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
			# Find date
			date_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-tooltip-datetime")
			d = date_data.find("time")["datetime"].split("-")
			date = f"{d[1]}-{d[2]}-{d[0]}"

			if date != target_date: # Expidites function
				continue

			# Find name
			n = event.find("h3", class_="tribe-events-calendar-month__calendar-event-title tribe-common-h8 tribe-common-h--alt")		
			name = n.text.strip() if hasattr(n, "text") else None
			if not name: continue

			# Set promo
			# promo_shows = ["Arthouse Comedy", "House Showcase"]
			# if any(p in name for p in promo_shows):
			# 	promo = "COMEDIEM"
			# 	# print(f"PROMO CODE SET FOR: {namle}")
			# else:
			# 	promo = None

			# Grooms name
			if "Arthouse Comedy" in name:
				name = "Stand Up NY Presents:"
				venue = "Arthouse Hotel"
			elif "Times Square" in name:
				name = "Stand Up NY Presents:"
				venue = "Fairfield by Marriott"
			else:
				venue = "Stand Up NY"	
			name = name_groom(name)
			
			# Find time
			time_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-datetime")
			t0 = time_data.find("time")["datetime"]
			t1 = datetime.strptime(t0, "%H:%M")
			time = t1.strftime("%-I:%M %p")

			# Build datetime
			format_date = '%m-%d-%Y-%I:%M %p'
			datetime_ = datetime.strptime(f"{date}-{time}", format_date)

			# Find month_day
			month, day, year = date.split("-")[:]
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

			# Find tickets_link
			tickets_link = n.find("a")["href"]

			# Find price & two_drink_min
			two_drink_min = False
			price = None
			page2 = requests.get(tickets_link)
			soup2 = BeautifulSoup(page2.content, "html.parser")

			# Inactive ticket_link
			if soup2.find("div", class_="tribe-tickets__tickets-item-content tribe-tickets__tickets-item-content--inactive"): continue

			flags = ["$18 Drink Minimum", "2 Item Minimum", "2 Drink Minimum"]
			# For subtext on show page, underneath "General Admission" -- ie. House Showcase
			if soup2.find("div", class_="tribe-common-b2 tribe-common-b3--min-medium tribe-tickets__tickets-item-details-content"):
				two_drink_min = True if any(x in soup2.find("div", class_="tribe-common-b2 tribe-common-b3--min-medium tribe-tickets__tickets-item-details-content").text.strip() for x in flags) else False
			elif soup2.find("div", class_="tribe-events-single-event-description tribe-events-content"): # Donat show
				two_drink_min = True if any(x in soup2.find("div", class_="tribe-events-single-event-description tribe-events-content").text for x in flags) else False # Donat shows require two drink mins
			else:
				two_drink_min = False

			# Find price
			try:
				if "MOB" in name.upper():
					price = 0
				elif soup2.find("span", class_="tribe-amount"): # Price underneath "General Admission" -- ie. House Showcase
					price = int(float(soup2.find("span", class_="tribe-amount").text))
				elif soup2.find("div", class_="tribe-events-single-event-description tribe-events-content"):
					price = [x for x in soup2.find("div", class_="tribe-events-single-event-description tribe-events-content").text.split() if "$" in x][0].lstrip("$")  # Donat show
				else:
					price = None
			except:
				price = None

			# Find address
			if "Arthouse" in venue:
				address = "2178 Broadway, New York, NY 10024"
				neighborhood = "Upper West Side"
			elif "Fairfield" in venue:
				address = "338 W 36th St., New York, NY 10018"
				neighborhood = "Times Square"
			else:
				address = "236 W 78th St, New York, NY 10024"
				neighborhood = "Upper West Side"

			# Build show obj
			show = Show(
				address=address,
				date=date,
				datetime_=datetime_,
				day_of_week=day_of_week,
				lineup=lineup, 
				month_day=month_day,
				name=name,
				neighborhood=neighborhood,
				price=price,
				# promo=promo
				tickets_link=tickets_link,
				time=time,
				two_drink_min=two_drink_min,
				venue=venue
			)
			shows.append(show)
	return shows