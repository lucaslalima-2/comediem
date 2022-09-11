"""
The following function parses http://thestandnyc.com/shows
Returns a list of show objects
Show Objects
	-date mm-dd-yyyy
	-name x
	-time xx:xx$$
	-venue

Last worked on: 08/12/2022
"""
import requests, re
from datetime import datetime
from bs4 import BeautifulSoup
from Classes.Show import Show

# Global Variables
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

yr = 2022

def analyze(events):
	shows = list()
	for event in events:
		# Find name
		name = event.find("a", href=True).text
		
		# Find date
		d = event.find_all("span", class_="show_date")[0].text
		date = f"{calendar[d.split()[0]]}-{d.split()[1].zfill(2)}-{yr}"

		# Find time
		time = "".join(event.find_all("span", class_="show_date")[1].text.split()[0:2])
		
		# Find datetime
		format_date = '%m-%d-%Y-%I:%M%p'
		datetime_ = datetime.strptime(f"{date}-{time}", format_date)

		# Find lineup
		lineup = list()
		lineup = [c.text for c in event.find_all("div", class_="col-4 col-md-3 col-xl-2 lineup-item") ]

		# Find price
		price = event.find("div", class_="price").text
		price = "".join(["0.00" if "FREE" in price.upper() else price.replace("$","")+".00"])
		
		# Create show object
		show = Show(
			name=name,
			date=date,
			datetime_=datetime_,
			time=time,
			twodrinkmin=False,
			venue="The Stand NYC (Gramercy)",
			lineup=lineup,
			price=price)
		shows.append(show)
	return shows

###
# Function
###
def parse():
	url = "https://thestandnyc.com/shows/"
	page = requests.get(url)
	soup = BeautifulSoup(page.content, "html.parser")

	# Return list
	shows = list()

	# Find name - first event has class_="row show_row first week"
	first_event = [soup.find("div", class_="row show_row first_week")]
	shows += analyze(first_event)

	# All Subsequent events
	events = soup.find_all("div", class_="row show_row")
	shows += analyze(events)
	return shows