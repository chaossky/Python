class HelloMixIn:
    def greeting(self):
        print("안녕하세요?")
        
class Person():
    def __init__(self,name):
        self.name=name
        
class Student(HelloMixIn,Person):
    def study(self):
        print("공부하기")
        
class Teacher(HelloMixIn,Person):
    def teach(self):
        print("가르치기")