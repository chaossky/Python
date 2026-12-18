class Duck:
    def quack(self):print("Quack~!!")
    def feathers(self):print("A duck has white and grey feathers.")
    
class Person:
    def quack(self):print("A Person imitates a duck. Quack~!!")
    def feathers(self):print("A person show a feather that picked from ground.")
    
def in_the_forest(duck):
    duck.quack()
    duck.feathers()
    
donald=Duck()
james=Person()
in_the_forest(donald)
in_the_forest(james)