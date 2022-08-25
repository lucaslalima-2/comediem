"""
Show Class definition
Stores all essential information pertaining to any show

Lucas LaLima
Last Modified: 08/23/2022
"""

import datetime

class Show(object):
	"""docstring for Show"""
	def __init__(self, 
		date=None,
		datetime_=None,
		lineup=None,
		name=None,
		price=None,
		time=None,
		twodrinkmin=None,
		venue=None,
		):
		
		self.date = date
		self.datetime_ = datetime_
		self.name = name
		self.price = price
		self.time = time
		self.twodrinkmin = twodrinkmin
		self.venue = venue
		self.lineup = lineup

	def update(self,
		date=None,
		datetime_=None,
		lineup=None,
		name=None,
		price=None,
		time=None,
		twodrinkmin=None,
		venue=None
		):
		if date!=None: self.date=date
		if datetime_!=None: self.datetime_=datetime_
		if lineup!=None: self.lineup=lineup
		if name!=None: self.name=name
		if price!=None: self.price=price
		if time!=None: self.time=time
		if twodrinkmin!=None: self.twodrinkmin=twodrinkmin
		if venue!=None: self.venue=venue
		return


	def __str__(self):
		return("{}\n\tDATE: {}\
			\n\tTIME: {}\
			\n\tVENUE: {}\
			\n\tLINEUP: {}\
			\n\tPRICE: {}\
			\n\tTWO DRINK MIN: {}\
			\n\n".format(
			self.name,
			self.date,
			self.time,
			self.venue,
			self.lineup,
			self.price,
			self.twodrinkmin)
		)

	def __repr__(self):
		return("{}|{}|{}|{}".format(
			self.name,
			self.date,
			self.time,
			self.venue)
		)