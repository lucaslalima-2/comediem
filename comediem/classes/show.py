"""
Show Class definition
Stores all essential information pertaining to any show.
"""

from calendar import month

class Show(object):
	"""docstring for Show"""
	def __init__(self, 
		album_recording = False,
		address = None,
		and_more = False,
		comment = None,
		date = None,
		datetime_ = None,
		day_of_week = None, # can be deduced from datetime_
		favorite_show = False,
		headliner = False,
		hosted_by = False,
		lineup = [],
		month_day = None, # can be deduced from datetime_
		name = None,
		neighborhood = None,
		price = None,
		promo = None,
		roast_battle = False,
		room = "Main",
		secret_lineup = False,
		sold_out = False,
		tickets_link = None,
		time = None,
		two_drink_min = False,
		venue = None,
		):
		
		self.album_recording = album_recording
		self.address = address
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
		self.neighborhood = neighborhood
		self.name = name
		self.price = price
		self.promo = promo
		self.roast_battle = roast_battle
		self.room = room
		self.secret_lineup = secret_lineup
		self.sold_out = sold_out
		self.time = time
		self.tickets_link = tickets_link
		self.two_drink_min = two_drink_min
		self.venue = venue

	def update(self, parm, val,):
		if parm == "append":
			if isinstance(val, str):
				if len(val)==0 or val == "None":
					self.lineup = list()
				else:
					self.lineup.append(val)
			else:
				self.lineup = val
		if parm == "album_recording": self.album_recording = val
		if parm == "address": self.address = val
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
					new_lu = [x.lstrip() for x in val.split(",") if bool(x) is not None] 
					self.lineup = new_lu
			else:
				self.lineup = val
		if parm == "month_day": self.month_day = val
		if parm == "name": self.name = val
		if parm == "neighborhood": self.neighborhood = val
		if parm == "price": self.price = val
		if parm == "promo": self.promo = val
		if parm == "roast_battle": self.roast_battle = val
		if parm == "room": self.room = val
		if parm == "time": self.time = val
		if parm == "tickets_link": self.tickets_link = val
		if parm == "two_drink_min" or parm=="two_drink_minimum": self.two_drink_min = val
		if parm == "secret_lineup": self.secret_lineup = val
		if parm == "sold_out": self.sold_out = val
		if parm == "venue": self.venue = val
		return

	def __str__(self):
		return(f"{self.name} {self.time} {self.venue} {self.room} {self.lineup} {self.sold_out}")

	def __repr__(self):
		return(f"{self.name}|time:{self.time}|room:{self.room}|lineup:{self.lineup}")

	def audit_show_data(self):
		audit = "Name: {}\n\tDatetime: {}\n\tVenue: {}\n\tRoom: {}\n\tNeighborhood: {}\n\tLineup: {}\n\tPrice: {}\n\tComment: {}\n\tPromo: {}\n\tTickets Link: {}\n\tAlbum Rec: {}\n\tAnd More: {}\n\tSold Out: {}\n\tHeadliner: {}\n\tHosted By: {}\n\tFavorite Show: {}".format(
			self.name,
			self.datetime_,
			self.venue,
			self.room,
			self.neighborhood,
			self.lineup,
			self.price,
			self.comment,
			self.promo,
			self.tickets_link,
			self.album_recording,
			self.and_more,
			self.sold_out,
			self.headliner,
			self.hosted_by,
			self.favorite_show
		)
		return audit

	def audit_venue_data(self):
		audit = "Show Name: {}\n\tVenue: {}\n\tNeighborhood: {}\n\tRoom: {}".format(
			self.name,
			self.venue,
			self.neighborhood,
			self.room
		)
		return(audit)