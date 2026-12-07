class BMW:
    def fuel_type(self):
        print("Fuel Type: Petrol")

    def max_speed(self):
        print("Max Speed: 240 km/h")


class Ferrari:
    def fuel_type(self):
        print("Fuel Type: Petrol")

    def max_speed(self):
        print("Max Speed: 340 km/h")


# Create objects for both classes
car_bmw = BMW()
car_ferrari = Ferrari()

# Implement polymorphism by iterating through the objects
for car in (car_bmw, car_ferrari):
    car.fuel_type()
    car.max_speed()
