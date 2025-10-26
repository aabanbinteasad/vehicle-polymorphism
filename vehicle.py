class BMW:
    def __init__(self, model):
        self.model = model

    def start_engine(self):
        return f"{self.model}: Engine roars with German precision! 🚗💨"

    def top_speed(self):
        return f"{self.model}: Top speed is 250 km/h."


class Ferrari:
    def __init__(self, model):
        self.model = model

    def start_engine(self):
        return f"{self.model}: Engine screams with Italian passion! "

    def top_speed(self):
        return f"{self.model}: Top speed is 330 km/h."

def car_performance(car):
    print(car.start_engine())
    print(car.top_speed())
    print("-" * 50)

bmw_car = BMW("BMW M4")
ferrari_car = Ferrari("Ferrari F8")

for car in (bmw_car, ferrari_car):
    car_performance(car)
