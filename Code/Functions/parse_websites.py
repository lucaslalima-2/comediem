"""
Parses following websites for comedy shows
Last worked on: 09-16-2022
"""

# Imported libriaries
from Parsers import stand_nyc
from Parsers import nycc
from Parsers import carolines
from Parsers import tiny_cupboard
from Parsers import comedy_cellar
from Parsers import comedy_shop
from Parsers import dont_tell
from Parsers import bklyn_cc
from Parsers import broadway_cc
from Parsers import eastville_cc
from Parsers import gotham_cc
from Parsers import stand_up_ny
from Parsers import westside_cc

def parse(target_date):

    # Return variable
    shows = list()

    # Parsed websites
    shows += stand_nyc.parse()
    shows += nycc.parse()
    shows += carolines.parse()	
    shows += tiny_cupboard.parse()
    shows += comedy_cellar.parse(target_date)
    shows += comedy_shop.parse()
    shows += dont_tell.parse()
    shows += bklyn_cc.parse()
    shows += broadway_cc.parse()
    shows += eastville_cc.parse()
    shows += gotham_cc.parse()
    shows += stand_up_ny.parse()
    # shows += westside_cc.parse() # in progress

    ### Candidates for more scraping
	# St. Marks Comedy Club - https://www.stmarkscomedyclub.com/upcoming-shows/ --- Not posted
	# Grisly Pear --- https://www.grislypearstandup.com/calendar --- next
	# Drule Comedy --- Instagram,  https://www.instagram.com/drulecomedy/?hl=en
	# Greenwich Village Comedy Club --- www.greenwichvillagecomedyclub.com/calendar
	###

    return shows