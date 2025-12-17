import pandas as pd
from pandas import DataFrame

df: DataFrame = pd.read_csv("hotels.csv", dtype={'id':str})


class Hotel:
	def __init__(self, h_id):
		self.h_id = h_id
		self.h_name = df.loc[df['id'] == self.h_id, "name"].squeeze()
	
	def book(self):
		"""Books a hotel by changing its availability to no."""
		df.loc[df['id'] == self.h_id, "available"] = "no"
		df.to_csv("hotels.csv", index=False)
		
	
	def available(self):
		"""Check is hotel is available to book."""
		availability = df.loc[df["id"] == self.h_id, "available"].squeeze()
		if availability == "yes":
			return True
		else:
			return False


class ReservationTicket:
	def __init__(self, customer_name, hotel_object):
		self.name = customer_name
		self.h_obj = hotel_object
	
	def generate(self):
		"""Generates the reservation ticket."""
		content = f"""
		Thank you for your reservation!
		Here are your booking data:
		Name: {self.name}
		Hotel name: {self.h_obj.h_name}
		"""
		
		return content
	
	
if __name__ == "__main__":
	print(df)
	hotel_id = input("Enter the id of the hotel: ")
	
	hotel = Hotel(hotel_id)
	if hotel.available():
		hotel.book()
		name = input("Enter your name: ")
		reservation_ticket = ReservationTicket(name, hotel)
		print(reservation_ticket.generate())
	else:
		print("Hotel is not free.")