import math


class Bike:
    def __init__(self):
        self.power = False
        self.started = False
        self.acceleration = 0



    def is_off(self,user_input):
       if user_input == "off":
           return "yes bike is off"
       else:
           return "you are wrong"

    def is_on(self,user_input):
           if user_input == "on":
               print(self.power)
               return "yes bike is on"
           else:
               return "you are wrong"


    def is_on_gear_one(self,user_input):
        if user_input > 0 and user_input <= 20:
            v = 16
            u = 15
            s = 10
            return math.pow(v,2) - math.pow(u,2) / (2 * s)
        return 0

    def is_on_gear_two(self,user_input):
        if user_input >= 21 and user_input <= 30:
            v = 26
            u = 24
            s = 15
            return math.pow(v,2) - math.pow(u,2) / (2 * s)
        return 0

    def is_on_gear_three(self,user_input):
        if user_input > 31 and user_input <= 40:
            v = 38
            u = 35
            s = 20
            return math.pow(v,2) - math.pow(u,2) / (2 * s)
        return 0

    def is_on_gear_four(self,user_input):
        if user_input > 41:
            v = 48
            u = 44
            s = 25
            return math.pow(v,2) - math.pow(u,2) / (2 * s)
        return 0




    def get_power(self):
        return self.power
    
    def is_powerOn(self):
        self.power = True
    
    def is_powerOff(self):
         self.power = False
    def is_started(self):
        self.started = True
        
