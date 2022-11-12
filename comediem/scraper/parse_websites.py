"""
Parses following websites for comedy shows
"""

# Imported libriaries
from comediem.scraper.parsers import stand_nyc
from comediem.scraper.parsers import nycc
from comediem.scraper.parsers import carolines
from comediem.scraper.parsers import tiny_cupboard
from comediem.scraper.parsers import comedy_cellar
from comediem.scraper.parsers import comedy_shop
from comediem.scraper.parsers import dont_tell
from comediem.scraper.parsers import bklyn_cc
from comediem.scraper.parsers import broadway_cc
from comediem.scraper.parsers import eastville_cc
from comediem.scraper.parsers import gotham_cc
from comediem.scraper.parsers import stand_up_ny
from comediem.scraper.parsers import westside_cc
from comediem.scraper.parsers import tribeca_cc
from comediem.scraper.parsers import grisly_pear
from comediem.scraper.parsers import comic_strip
from comediem.scraper.parsers import cysk

# Parsed websites
def parse(target_date):
    shows = list()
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
    shows += grisly_pear.parse()
    shows += comic_strip.parse()
    # shows += tribeca_cc.parse() # website is down
    # shows += westside_cc.parse() # in progress
    # shows += cysk.parse()
    return shows