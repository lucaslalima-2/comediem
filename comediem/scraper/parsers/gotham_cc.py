"""
The following function parses https://newyorkcomedyclub.com/calendar
Lineups are missing. Dependent on flyer image provided.
"""

# Imported libaries
from asyncio import exceptions
import requests, re, json, pytz, os, easyocr
from datetime import datetime, timedelta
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

# Grooms name
def groom(name):
	upper_name = name.upper()
	if "GOTHAM ALL-STARS" in upper_name: name = "Gotham's All-Stars"
	return name

# Parse function
def parse():
	print("Entering gotham_cc.py")
	# url = "https://www.gothamcomedyclub.com/calendar"
	# page = requests.get(url)
	# soup = BeautifulSoup(page.content, "html.parser")
	
	# Return list
	shows = list()

	# Parse for events
	# events = soup.find_all("div", class_="eventlist-column-info")
	# events = soup.find_all("script")
	# aws_script = events[-1]
	r = requests.get("https://gothameventsbucket.s3.amazonaws.com/events.json" ) # Stole JSON from BS4 script at bottom
	parsed = json.dumps(r.json())
	j = json.loads(parsed)

	# Storing timezone
	timezone = pytz.timezone("America/New_York")

	# Build ocr reader
	reader = easyocr.Reader(lang_list=["en"])

	# Bad words
	exemptions = ["GOTHAM", "COMEDY", "CLUB", "SHOWCASE", "LINEUP"]

	# Parses json
	j = j[:5] # Only take first 5 shows, most in a single day
	for event in j:
		# Find name
		name = event["name"]
		name = groom(name)

		# Find date, time, datetime
		t = event["event-starts"]
		# I have double-checked this delta
		# If incorrect again, need to find a new, robust way of finding time of shows
		# Saturday shows should be at 6, 8, 10:30pm
		obj = datetime.strptime(t[:-1], '%Y-%m-%dT%H:%M:%S.%f').astimezone(pytz.timezone('US/Eastern')) - timedelta(hours=5)


		time = obj.time().strftime("%-I:%M %p")
		date = obj.date().strftime("%m-%d-%Y")
		datetime_ = datetime.strptime(f"{date}-{time}", '%m-%d-%Y-%I:%M %p')

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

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

		# Find price
		price = event["ticket-price-2"]
		price = price.lstrip("$").split(".")[0]

		# Find lineup via most popular image
		if "image" in event:
			img_link = event["image"]["url"]
			img_data = requests.get(img_link).content
			# Saves img as "./temp/temp.jpg"
			with open('./temp/temp.jpg', 'wb') as handler:
				handler.write(img_data)
			img_txt = reader.readtext("./temp/temp.jpg", detail=0)
			lineup = [x for x in img_txt if x.isupper() and not re.search("\d", x)]
			lineup = [x for x in lineup if not any(word in x.upper() for word in exemptions)]
			os.remove("./temp/temp.jpg")
		else:
			lineup = list()

		# Helps remove unwanted lineup entries
		if lineup:
			# for l in lineup:
			# 	if l.upper() in name.upper():
			# 		lineup.remove(l)
			lineup = [l for l in lineup if l.upper() not in name.upper() and l.upper() not in exemptions]
	
		# Find two drink minimum
		phrases = ["2 drink minimum", "2 beverage minimum", "2 item minimum", "2 beverages minimum", "1 item minimum"]
		tdm = True if any(phrase in event["show-bio"] for phrase in phrases) else False

		# Find tickets_link
		tickets_link = event["listing-url"]

		# Build show obj
		show = Show(
			address="208 W 23rd St, New York, NY 10011",
			date = date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			neighborhood="Chelsea",
			price = price,
			tickets_link=tickets_link,
			time=time,
			two_drink_min=tdm,
			venue = "Gotham Comedy Club",
		)
		shows.append(show)
	return shows
