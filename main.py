
# 9-m
class PhoneBattery:
    def __init__(self, percent):
        self.percent = percent

    def use(self, amount):
        self.percent -= amount
        if self.percent <= 0:
            self.percent = 0
            print("Quvvat tugadi")
        else:
            print(f"Batareya: {self.percent}%")

    def charge(self, amount):
        self.percent += amount
        print(f"Batareya: {self.percent}%")


ph = PhoneBattery(50)
ph.use(10)
ph.use(50)
ph.charge(30)


# 10-m
class CinemaTicket:
    def __init__(self, movie, price, is_booked=False):
        self.movie = movie
        self.price = price
        self.is_booked = is_booked

    def book(self):
        if self.is_booked:
            print("Allaqachon band")
        else:
            self.is_booked = True
            print("Chipta band qilindi")

    def cancel(self):
        self.is_booked = False
        print("Bron bekor qilindi")


c = CinemaTicket("Avatar", 40000)
c.book()
c.book()
c.cancel()
c.book()


