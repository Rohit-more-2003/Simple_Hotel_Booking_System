import pandas as pd

df = pd.read_csv("hotels.csv", dtype={'id':str})
df_cards = pd.read_csv("cards.csv", dtype=str).to_dict(orient="records")
df_cards_security = pd.read_csv("card_security.csv", dtype=str)

class Hotel:
	def __init__(self, h_id):
		self.h_id = h_id
		self.h_name = df.loc[df['id'] == self.h_id, "name"].squeeze()
	
	def book(self):
		"""Book a hotel by changing its availability to no."""
		df.loc[df['id'] == self.h_id, "available"] = "no"
		df.to_csv("hotels.csv", index=False)
		
	
	def available(self):
		"""Check if hotel is available to book."""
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
		"""Generate the reservation ticket."""
		content = f"""
		Thank you for your reservation!
		Here are your booking data:
		Name: {self.name}
		Hotel name: {self.h_obj.h_name}
		"""
		
		return content
	
	
class CreditCard:
	def __init__(self, number):
		self.number = number
	
	def validate(self, expiration, holder, cvc):
		"""Validate the user credit card"""
		card_data = {'number': self.number, 'expiration': expiration,
		             'holder': holder, 'cvc': cvc}
		
		if card_data in df_cards:
			return True
		else:
			return False
	
	
class SecureCreditCard(CreditCard):
	def authenticate(self, given_password):
		password = df_cards_security.loc[df_cards_security['number'] == self.number, 'password'].squeeze()
		if password == given_password:
			return True
		else:
			return False
	
	
if __name__ == "__main__":
	print(df)
	hotel_id = input("Enter the id of the hotel: ")
	
	hotel = Hotel(hotel_id)
	if hotel.available():
		credit_card = SecureCreditCard(number="1234")
		if credit_card.validate(expiration="12/26", holder="JOHN SMITH", cvc="123"):
			if credit_card.authenticate(given_password="mypass1"):
				hotel.book()
				name = input("Enter your name: ")
				reservation_ticket = ReservationTicket(name, hotel)
				print(reservation_ticket.generate())
			else:
				print("Credit card authentication failed.")
		else:
			print("There was a problem with your payment.")
	else:
		print("Hotel is not free.")