from typing import Any


class Vehicle:
    """Anything that can carry people or goods from place to place."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 max_range: float | None = None, seats: int | None = None) -> None:
        self.colour = colour
        self.weight = weight
        self.max_speed = max_speed
        self.max_range = max_range
        self.seats = seats

    def move(self, speed: float) -> None:
        """Report that the vehicle is moving.

        :param speed: current speed in km/h
        """
        print(f"The vehicle is moving at {speed} km/h")


class Car(Vehicle):
    """A road vehicle with a body style such as SUV or hatchback."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 form_factor: str, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, **kwargs)
        self.form_factor = form_factor

    def move(self, speed: float) -> None:
        """Report that the car is driving.

        :param speed: current speed in km/h
        """
        print(f"The car is driving at {speed} km/h")


class Electric(Car):
    """A car powered by a battery."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 form_factor: str, battery_capacity: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, form_factor, **kwargs)
        self.battery_capacity = battery_capacity

    def move(self, speed: float) -> None:
        """Report the speed together with the range on a full charge.

        :param speed: current speed in km/h
        """
        print(f"The electric car is driving at {speed} km/h "
              f"and has a maximum range of {self.max_range} km")


class Petrol(Car):
    """A car powered by a petrol engine."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 form_factor: str, fuel_capacity: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, form_factor, **kwargs)
        self.fuel_capacity = fuel_capacity

    def move(self, speed: float) -> None:
        """Report the speed together with the range on a full tank.

        :param speed: current speed in km/h
        """
        print(f"The petrol car is driving at {speed} km/h "
              f"and has a maximum range of {self.max_range} km")


class Plane(Vehicle):
    """A vehicle that flies on fixed wings."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 wingspan: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, **kwargs)
        self.wingspan = wingspan

    def move(self, speed: float) -> None:
        """Report that the plane is flying.

        :param speed: current speed in km/h
        """
        print(f"The plane is flying at {speed} km/h")


class Propeller(Plane):
    """A plane driven by a propeller."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 wingspan: float, propeller_diameter: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.propeller_diameter = propeller_diameter

    def move(self, speed: float) -> None:
        """Report that the propeller plane is flying.

        :param speed: current speed in km/h
        """
        print(f"The propeller plane is flying at {speed} km/h")


class Jet(Plane):
    """A plane driven by jet engines."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 wingspan: float, engine_thrust: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, wingspan, **kwargs)
        self.engine_thrust = engine_thrust

    def move(self, speed: float) -> None:
        """Report that the jet is flying.

        :param speed: current speed in km/h
        """
        print(f"The jet is flying at {speed} km/h")


class FlyingCar(Car, Plane):
    """A car that can also take off and fly."""

    def __init__(self, colour: str, weight: float, max_speed: float,
                 form_factor: str, wingspan: float, **kwargs: Any) -> None:
        super().__init__(colour, weight, max_speed, form_factor=form_factor,
                         wingspan=wingspan, **kwargs)

    def move(self, speed: float) -> None:
        """Report that the flying car is on the road or in the air.

        :param speed: current speed in km/h
        """
        print(f"The flying car is driving or flying at {speed} km/h")


class Animal:
    """An animal, unrelated to vehicles but able to move too."""

    def move(self, speed: float) -> None:
        """Report that the animal is moving.

        :param speed: current speed
        """
        print(f"The animal is moving at a speed of {speed}")


generic_vehicle = Vehicle("black", 900, 160)
generic_vehicle.move(60)

car = Car("white", 1300, 210, "Estate")
car.move(110)

electric_car = Electric("silver", 1700, 225, "Saloon", 82, max_range=480)
electric_car.move(90)

petrol_car = Petrol("orange", 1250, 190, "Hatchback", 45, max_range=650)
petrol_car.move(120)

generic_electric_car = Electric("red", 1000, 200, "SUV", 100, max_range=500, seats=5)
generic_electric_car.move(100)
print("Seats:", generic_electric_car.seats)

plane = Plane("white", 41000, 870, 34.1)
plane.move(780)

propeller = Propeller("yellow", 1100, 300, 10.9, 1.9, seats=4)
propeller.move(230)
print("Propeller diameter:", propeller.propeller_diameter, "m")

jet = Jet("grey", 79000, 945, 35.8, 120.6, max_range=6100)
jet.move(900)
print("Jet thrust:", jet.engine_thrust, "kN, range:", jet.max_range, "km")

generic_flying_car = FlyingCar("red", 1000, 200, "SUV", 30, seats=5)
generic_flying_car.move(100)
print(generic_flying_car.seats, generic_flying_car.wingspan, generic_flying_car.form_factor)

generic_flying_car_2 = FlyingCar(colour="red", weight=1000, max_speed=200,
                                 form_factor="SUV", wingspan=30, seats=5)
generic_flying_car_2.move(100)

generic_animal = Animal()
generic_animal.move(20)

movable_objects: list[Vehicle | Animal] = [generic_vehicle, generic_electric_car,
                                           generic_flying_car, generic_animal]
for movable_object in movable_objects:
    movable_object.move(20)