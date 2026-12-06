import random

class Hat :
    houses = ["A", "B", "C"]

    @classmethod
    def sort(cls, name) :
        return random.choice(cls.houses)        

#Hat.sort("Harry")
#print(Hat.houses)
#print(Hat.sort("ganesh"))