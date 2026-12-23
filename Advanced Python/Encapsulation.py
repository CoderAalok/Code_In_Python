"Encapsulation: Data organizing and access control   (Wrapping data attributes and functionality(method) within a single unit(class))"

class Car:
    def __init__(self, speed=0, distance=100, time=1):
        """Distance in Kilometer, Speed in km/hr,  and time in hour"""
        self.speed = speed
        self.__distance = distance
        self.__time = time

    def engine(self):
        self.__distance -= self.speed * self.__time
        if self.__distance == 0:
            print(f"Arrived at distination {self.__distance} km ahead.")
            self.__distance = 100 # distance reset after arrived
            return
        print(f"Distance: {abs(self.__distance)} km ahead.")

    @property 
    def time(self):
        return self.__time

    @time.setter
    def time(self, new_time):
        try:
            if new_time > 0:
                self.__time = new_time
            else:
                raise Exception('Time should be positive!')
        except Exception as e:
            print(f"Error: {e}")
        
obj = Car(50)
obj.engine()

obj = Car(5)
obj.engine()

# obj.time = 5
obj.engine()
obj.engine()



