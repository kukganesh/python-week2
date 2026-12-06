from hat import Hat

class Student :
    def __init__ (self, name) :
        self.name = name
        self.house = Hat.sort(name)

    def __str__(self):
        return f"{self.name} from {self.house}"

    @property
    def name(self) :
        return self._name

    @name.setter
    def name(self, name) :
        if not name:
            raise ValueError("Missing Name")
        self._name = name
 

    @classmethod
    def get(cls) :
        name = input("Name: ")
        #house = input("House: ")
        return cls(name)
    


def main():
    student = Student.get()
    print(student)

if __name__ == "__main__" :
    main()