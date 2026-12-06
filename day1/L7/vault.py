class Vault :
    def __init__(self, rupees = 0, paisa = 0):
        self.rupees = rupees
        self.paisa = paisa

    def __str__(self) :
        return(f"{self.rupees} rupees, {self.paisa} paisa")

    def __add__(self, other) :
        rupees = self.rupees + other.rupees
        paisa = self.paisa + other.paisa 
        return Vault(rupees, paisa)

potter = Vault(100,12)
print(potter)

weasly = Vault(20,10)
print(weasly)

total = potter + weasly
print(total)