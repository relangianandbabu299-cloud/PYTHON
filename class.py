class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.is_running = False

    def start(self):
        if not self.is_running:
            self.is_running = True
            print(f"The {self.year} {self.make} {self.model} is now starting.")
        else:
            print(f"The {self.year} {self.make} {self.model} is already running.")

    def stop(self):
        if self.is_running:
            self.is_running = False
            print(f"The {self.year} {self.make} {self.model} is now stopping.")
        else:
            print(f"The {self.year} {self.make} {self.model} is already stopped.")
my_car = Car("Toyota", "Camry", 2000)
my_car.start()
my_car.stop()
