class Dog:
    def sound(self):
        print('Dog-bow bow')

    def mamal(self):
        print('yes it\'s mamal')

class Cat:
    def sound(self):
        print('Cat-meow meow')

    def mamal(self):
        print('yes it\'s mamal')
              


class Horse:
    def sound(self):
        print('Horse-half half')

    def mamal(self):
        print('yes it\'s mamal')


def sound_anml(obj):
    obj.sound()
    obj.mamal()

obj1=Dog()

obj2=Cat()

obj3=Horse()

sound_anml(obj1)
print('')
sound_anml(obj2)
print('')
sound_anml(obj3)

