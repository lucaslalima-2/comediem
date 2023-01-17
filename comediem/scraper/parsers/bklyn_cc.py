"""
The following function parses https://newyorkcomedyclub.com/calendar
"""

# Imported libraries
import requests, json, math
from bs4 import BeautifulSoup
from datetime import datetime
from comediem.classes.show import Show

# Global Variables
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
	"Sep":"09",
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

# Function
def parse():
	print("Entering bklyn_cc.py")
	url = "https://www.oldmanhustle.com/bkcomedyclub"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")
	
	# How you print out soup of TinyCupboard website
	# out = open("soup_BrooklynComedyClub.html", "wb")
	# out.truncate()
	# out.write(soup.prettify("UTF-8"))
	# exit()

	# Return list
	shows = list()

	# Parse for events
	# events = soup.find_all("div", class_="eventlist-column-info")
	events = soup.find_all("article", class_="eventlist-event eventlist-event--upcoming eventlist-event--hasimg eventlist-hasimg")

	# At most 10 events per day
	events = events[:10]

	for event in events:
		# Find name
		name = event.find("h1", class_="eventlist-title").text

		# Truncate name
		if "FUNNY PEOPLE" in name.upper():
			name = "FUNNY PEOPLE"
			
		# Find date
		d = event.find("time", class_="event-date")
		month, day, year = calendar[d.text.split()[1]], d.text.split()[2].rstrip(","), d.text.split()[3]
		date = f"{month}-{day.zfill(2)}-{year}"

		# Find time
		time = event.find("span", class_="event-time-12hr").text

		# Find datetime
		format_date = '%m-%d-%Y-%I:%M %p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find month_day
		month_abr = month_map[month]
		tag = day[-1]
		if tag == "1" and day != "11": tag = "st"
		elif tag == "2" and day != "12": tag = "nd"
		elif tag == "3" and day != "13": tag = "rd"
		else: tag = "th"
		month_day = f"{month_abr} {day}{tag}"

		# Find DOW
		day_of_week = datetime_.strftime('%A') # Monday, Tuesday, etc.

		# Find lineup, twodrinkmin
		paragraphs = event.find_all("p") # p->paragraphs
		lineup, price, twodrinkmin = list(), None, False
		for p in paragraphs:
			if "(@" in p.text or "(" in p.text:
				data = p.text.lstrip(":").split()
				index = [i for i, s in enumerate(data) if "(" in s][0] # Finds first "("
				comedian = " ".join(data[0:index])
				if "comics" in comedian: continue
				if "HOSTED BY" in comedian.upper(): comedian = comedian.upper().split("HOSTED BY ")[-1].title()
				lineup.append(comedian)
			# elif "$" in p.text.upper() and price==None:
			# 	price = p.text.split()[0]
			elif "2 Drink Minimum" in p.text:
				twodrinkmin = True
			else:
				pass
		
		# Groom lineup
		lineup = [x.replace("Host ", "") for x in lineup]
		lineup = [x.replace("Featuring: ", "") for x in lineup]
		lineup = [x.replace("and ","") for x in lineup]
		lineup = list(filter(None, lineup))
		
		# Find price & tickets_link
		prices = list()
		tickets = event.find_all("div", class_="sqs-block-content")[-1] # Button is last block-content, this is an assumption
		link = tickets.find("a", href=True)
		if link:
			tickets_link = link["href"]
			eventbrite = requests.get(tickets_link)
			if eventbrite.status_code == 404: continue # show ended
			soup2 = BeautifulSoup(eventbrite.content, "html.parser")
			script = soup2.find("script", type="application/ld+json")
			if script:
				json_object = json.loads(script.contents[0])
			else:
				break

			if "offers" in json_object:
				for k,v in json_object["offers"][0].items():
					if "PRICE" in k.upper() and k != "priceCurrency":
						# prices.add(json_object["offers"][0][k])
						prices.append(json_object["offers"][0][k])
						
		if prices:
			price = math.ceil(float(prices[0]))
		else:
			price = "19"

		# If Happy Hour show, there's a free beer/cocktail
		# if "Happy Hour" in name: comment = "Free Drink"
		comment = "Free Drink" if "Happy Hour" in name else None

		# Build show obj
		show = Show(
			address="308 Bedford Ave Rear, Brooklyn, NY 11249", 
			comment=comment,
			date=date,
			datetime_=datetime_,
			day_of_week=day_of_week,
			lineup=lineup,
			month_day=month_day,
			name=name,
			neighborhood="Williamsburg",
			venue="BKLYN Comedy Club",
			two_drink_min=twodrinkmin,
			tickets_link=tickets_link if link else "https://www.oldmanhustle.com/bkcomedyclub",
			time=time,
			price=price,
		)
		shows.append(show)
	return shows