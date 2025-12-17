import pandas as pd

df = pd.read_csv("hotels.csv")

class Hotel:
	def __init__(self, h_id):
		pass
	
	def book(self):
		pass
	
	def available(self):
		pass


class ReservationTicket:
	def __init__(self, customer_name, hotel_object):
		pass
	
	def generate(self):
		pass
	
	
if __name__ == "__main__":
	print(df)
	hotel_id = input("Enter the id of the hotel: ")
	
	hotel = Hotel(hotel_id)
	if hotel.available():
		hotel.book()
		name = input("Enter your name: ")
		reservation_ticket = ReservationTicket(name, hotel)
		reservation_ticket.generate()
	else:
		print("Hotel is not free.")