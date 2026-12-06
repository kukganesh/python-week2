# TODO: catch TypeError in main (except (ValueError, TypeError)), use isinstance in the setter
from datetime import date as D
import sys
 
class Expense :
    def __init__(self, item, amount, date=None):
        self.item = item
        self.amount = amount
        if date == None :
            self.date = D.today()
        else :
            self.date = D.fromisoformat(date)

    def __str__(self):
        return f"{self.item} - {self.amount} ({self.date})"

    #getter
    @property
    def amount(self) :
        return self._amount

    @amount.setter 
    def amount(self, amount) :
        if amount <= 0 :
            raise ValueError("Amount must be greater than 0")
        
        self._amount = amount

def main():
    print(Expense("tea", 20.5))
    print(Expense("lunch", 120))
    print(Expense("Coffee", 60, "2025-12-06"))
    try :
        print(Expense("bad",-5))
    except ValueError as e :
        print(e)

if __name__ == "__main__" :
    main()