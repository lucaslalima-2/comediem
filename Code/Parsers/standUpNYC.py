"""
The following function parses https://newyorkcomedyclub.com/calendar
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/13/2022
"""
import requests, re, json, pytz, os
from bs4 import BeautifulSoup
from datetime import datetime, timezone, timedelta
from Classes.Show import Show
import easyocr

###
# Global Variables
###

yr = 2022

###
# Function
###
def parse():
	url = "https://www.standupny.com/shows/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Build ocr reader
	reader = easyocr.Reader(lang_list=["en"])

	# Parse for events
	events = soup.find_all("div", class_="tribe-events-calendar-month__events")
	for event in events:
		# Find name 
		n = event.find("h3", class_="tribe-events-calendar-month__calendar-event-title tribe-common-h8 tribe-common-h--alt")
		name = n.text.strip() if hasattr(n, "text") else None
		if not name: continue

		# Find time
		time_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-datetime")
		time = time_data.find("time")["datetime"]
	
		# Find date
		date_data = event.find("div", class_="tribe-events-calendar-month__calendar-event-tooltip-datetime")
		d = date_data.find("time")["datetime"].split("-")
		date = f"{d[1]}-{d[2]}-{d[0]}"

		# Build datetime
		format_date = '%m-%d-%Y-%H:%M'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find lineup via most popular image
		if "Showcase" in name: # Showcase Post
			img_wrapper = event.find("div", class_="tribe-events-calendar-month__calendar-event-featured-image-wrapper")
			img_link = img_wrapper.find("img", class_="tribe-events-calendar-month__calendar-event-featured-image")["src"]
			img_data = requests.get(img_link).content 
			# Saves img as "./temp/temp.jpg"
			with open('./temp/temp.jpg', 'wb') as handler:
				handler.write(img_data)
			img_txt = reader.readtext("./temp/temp.jpg", detail=0)
			start_ind = [img_txt.index(x) for x in img_txt[8:] if not x.islower() and not x.isupper()][0] # 8 is a guess for start of desired text
			end_ind = img_txt.index("STAND UP [ NY")
			lineup = [x for x in img_txt[start_ind:end_ind] if x.isupper()]
			os.remove("./temp/temp.jpg")
		else:
			lineup = None

		# Find price
		p = event.find("span", class_="tribe-events-c-small-cta__price")
		if hasattr(p, "text"):
			price = [re.sub("\s", "", e) for e in p.text.split("–")]
			price = [x.lstrip("$") for x in price ]
		else:
			price = None
		# price = p.text.strip().lstrip("$").split("–") if hasattr(p, "text") else None

		show = Show(
			name=name,
			time=time,
			date=date,
			datetime_=datetime_,
			lineup=lineup, 
			venue="Stand Up NY",
			price=price,
			twodrinkmin=True
			)
		shows.append(show)
	return shows
