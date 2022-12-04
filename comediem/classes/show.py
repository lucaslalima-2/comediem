"""
Show Class definition
Stores all essential information pertaining to any show.
Last Modified: 09/13/2022
"""

from calendar import month

class Show(object):
	"""docstring for Show"""
	def __init__(self, 
		album_recording = False,
		and_more = False,
		comment = None,
		date = None,
		datetime_ = None,
		day_of_week = None,
		favorite_show = False,
		headliner = False,
		hosted_by = False,
		lineup = [],
		month_day = None,
		name = None,
		price = None,
		promo = None,
		roast_battle = False,
		secret_lineup = False,
		sold_out = False,
		tickets_link = None,
		time = None,
		two_drink_min = False,
		venue = None,
		):
		
		self.album_recording = album_recording
		self.and_more = and_more
		self.comment = comment
		self.date = date
		self.datetime_ = datetime_
		self.day_of_week = day_of_week 
		self.favorite_show = favorite_show
		self.headliner = headliner
		self.hosted_by = hosted_by
		self.lineup = lineup
		self.month_day = month_day
		self.name = name
		self.price = price
		self.promo = promo
		self.roast_battle = roast_battle
		self.secret_lineup = secret_lineup
		self.sold_out = sold_out
		self.time = time
		self.tickets_link = tickets_link
		self.two_drink_min = two_drink_min
		self.venue = venue

	def update(self,
		parm,
		val,
		):

		if parm == "append":
			if isinstance(val, str):
				if len(val)==0 or val == "None":
					self.lineup = list()
				else:
					new_lu = [x for x in val.split()]
					self.lineup += new_lu
			else:
				self.lineup = val
		if parm == "album_recording": self.album_recording = val
		if parm == "and_more": self.and_more = val
		if parm == "comment": self.comment = val
		if parm == "date": self.date = val
		if parm == "datetime_": self.datetime_ = val
		if parm == "day_of_week": self.day_of_week = val
		if parm == "favorite_show": self.favorite_show = val
		if parm == "headliner": self.headliner = val
		if parm == "hosted_by": self.hosted_by = val
		if parm == "lineup":
			if isinstance(val, str):
				if len(val)==0 or val == "None":
					self.lineup = list()
				else:
					new_lu = [x.lstrip() for x in val.split(",")] 
					self.lineup = new_lu
			else:
				self.lineup = val
		if parm == "month_day": self.month_day = val
		if parm == "name": self.name = val
		if parm == "price": self.price = val
		if parm == "promo": self.promo = val
		if parm == "roast_battle": self.roast_battle = val
		if parm == "time": self.time = val
		if parm == "tickets_link": self.tickets_link = val
		if parm == "two_drink_min" or parm=="two_drink_minimum": self.two_drink_min = val
		if parm == "secret_lineup": self.secret_lineup = val
		if parm == "sold_out": self.sold_out = val
		if parm == "venue": self.venue = val
		return

	def __str__(self):
		return(f"{self.name}\
			\n\tDATE: {self.date}\
			\n\tDATETIME_: {self.datetime_}\
			\n\tDOW: {self.day_of_week}\
			\n\tMONTH_DAY: {self.month_day}\
			\n\tTIME: {self.time}\
			\n\tVENUE: {self.venue}\
			\n\tLINEUP: {self.lineup}\
			\n\tPRICE: {self.price}\
			\n\tTWO_DRINK_MIN: {self.two_drink_min}\
			\n\tALBUM RECORDING: {self.album_recording}\
			\n\tAND_MORE: {self.and_more}\
			\n\tCOMMENT: {self.comment}\
			\n\tFAVORITE SHOW: {self.favorite_show}\
			\n\tHEADLINER: {self.headliner}\
			\n\tHOSTED_BY: {self.hosted_by}\
			\n\tPROMO CODE: {self.promo}\
			\n\tROAST BATTLE: {self.roast_battle}\
			\n\tSECRET_LINEUP: {self.secret_lineup}\
			\n\tSOLD_OUT: {self.sold_out}\
			\n\tTICKETS_LINK: {self.tickets_link}\
			\n\n")

	def __repr__(self): return(f"{self.name}|time:{self.time}|lineup:{self.lineup}")