class Patient:
    def __init__(self, name, age, med_condition):
        self.name = name
        self.age = age
        self.med_condition = med_condition
        self.medications = []
        self.checked_in = False
    
    def check_in(self):
        self.checked_in = True
        print(f"{self.name} has been checked in for {self.med_condition}.")
    
    def take_med(self, medication):
        self.medications.append(medication)
        print(f"{self.name} has taken {medication}.")

    def is_recovered(self):
        return len(self.medications)>=2

p1 = Patient("Ria", 7, "fever")
p2 = Patient("Sam", 10, "cold")

p1.check_in()
p1.take_med("Paracetamol")
print(p1.is_recovered())  # should be False

p1.take_med("Cetirizine")
print(p1.is_recovered())  # should now be True

p2.check_in()
p2.take_med("Cough Syrup")
p2.take_med("Antihistamine")
print(p2.is_recovered())  # should be True
