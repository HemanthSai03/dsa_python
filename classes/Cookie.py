# class Cookie:
#     def __init__(self, color):
#         self.color = color

#     def get_color(self):
#         return self.color

#     def set_color(self, color):
#         self.color = color


# cookie_one = Cookie('green')
# cookie_two = Cookie('blue')

# print('Cookie one is', cookie_one.get_color())
# print('Cookie two is', cookie_two.get_color())

# cookie_one.set_color('yellow')

# print('\nCookie one is now', cookie_one.get_color())
# print('Cookie two is still', cookie_two.get_color())


class cookie:
    def __init__(self, color):
        self.color = color

    def get_color(self):
        return self.color
    
    def set_color(self,color):
        self.color = color

cookie_one = cookie('green')
cookie_two = cookie('blue')
print('Cookie one is', cookie_one.color)

cookie_one.get_color()

cookie_two.set_color('yellow')
print('Cookie one is now', cookie_one.color)