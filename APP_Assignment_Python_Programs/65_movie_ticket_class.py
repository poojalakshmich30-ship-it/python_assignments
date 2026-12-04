# A constructor stores the details of each movie ticket object.
class MovieTicket:
    def __init__(self, movie_name, theatre, seat_number):
        self.movie_name = movie_name
        self.theatre = theatre
        self.seat_number = seat_number

    def display(self):
        print("Movie:", self.movie_name)
        print("Theatre:", self.theatre)
        print("Seat:", self.seat_number)

ticket1 = MovieTicket("Kantara", "PVR Mysuru", "A10")
ticket2 = MovieTicket("Dune", "INOX Bengaluru", "B12")
ticket3 = MovieTicket("Interstellar", "PVR Madikeri", "C05")

ticket1.display()
print()
ticket2.display()
print()
ticket3.display()
