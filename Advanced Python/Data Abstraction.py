"Data Abstraction: Hiding all internal implementation and unnecessary features/methods and only show what necessary."

class TVRemote:
    def __init__(self):
        self.volume = 50

    def volUP(self):
        if self.volume < 100:
            self.volume += 1
            print(f"Volume: {self.volume}%")
        else:
            print("Volume: 100%")
    
    def volDown(self):
        if self.volume > 0:
            self.volume -= 1
            print(f"Volume: {self.volume}%")
        else:
            print("Volume: 0%")
    
    def tvON(self):
        print("Tv on")

    def tvOFF(self):
        print("Tv OFF")


remote = TVRemote()

remote.volUP()
remote.volUP()
remote.volUP()
remote.tvOFF()

            

# class Joystick:
#     def left(self):
#         print("Left move")

#     def right(self):
#         print("Righ move")

#     def top(self):
#         print("Up move")

#     def bottom(self):
#         print("Bottom move")


# play = Joystick()

# play.top()
# play.bottom()
# play.left()
# play.right()
