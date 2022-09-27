"""
Show Class definition
Stores all essential information pertaining to any show.
Last Modified: 09/13/2022
"""

from calendar import month

class Show(object):
	"""docstring for Show"""
	def __init__(self, 
		album_recording=False,
		date=None,
		datetime_=None,
		day_of_week=None,
		favorite_show=False,
		headliner=False,
		lineup=[],
		month_day=None,
		name=None,
		price=None,
		roast_battle=False,
		secret_lineup=False,
		time=None,
		two_drink_min=False,
		venue=None,
		):
		
		self.album_recording = album_recording
		self.date = date
		self.datetime_ = datetime_
		self.day_of_week = day_of_week 
		self.favorite_show = favorite_show
		self.headliner = headliner
		self.lineup = lineup
		self.month_day = month_day
		self.name = name
		self.price = price
		self.roast_battle = roast_battle
		self.secret_lineup = secret_lineup
		self.time = time
		self.two_drink_min = two_drink_min
		self.venue = venue

	def update(self,
		parm,
		val,
		):

		if parm=="album_recording": self.album_recording=val
		if parm=="date": self.date = val
		if parm=="datetime_": self.datetime_ = val
		if parm=="day_of_week": self.day_of_week = val
		if parm=="favorite_show": self.favorite_show = val
		if parm=="headliner": self.headliner = val
		if parm=="lineup":
			if len(val)==0 or val == "None":
				self.lineup = list()
			else:
				new_lu = [x.lstrip() for x in val.split(",")] 
				self.lineup = new_lu
		if parm=="month_day": self.month_day = val
		if parm=="name": self.name = val
		if parm=="price": self.price = val
		if parm=="roast_battle": self.roast_battle = val
		if parm=="time": self.time = val
		if parm=="two_drink_min" or parm=="two_drink_minimum": self.two_drink_min = val
		if parm=="secret_lineup": self.secret_lineup = val
		if parm=="venue": self.venue = val
		return

	def __str__(self):
		return(f"{self.name}\
			\n\tDATE: {self.date}\
			\n\tDOW: {self.day_of_week}\
			\n\tTIME: {self.time}\
			\n\tVENUE: {self.venue}\
			\n\tLINEUP: {self.lineup}\
			\n\tPRICE: {self.price}\
			\n\tTWO DRINK MIN: {self.two_drink_min}\
			\n\tROAST BATTLE: {self.roast_battle}\
			\n\tFAVORITE SHOW: {self.favorite_show}\
			\n\tHEADLINER: {self.headliner}\
			\n\tSECRET_LINEUP: {self.secret_lineup}\
			\n\n")

	def __repr__(self): return(f"{self.name}")