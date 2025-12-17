import random
class fruitquiz:
    def __init__(self):
        self.fruits={"apple":"red","orange":"orange","watermelon":"green","banana":"yellow"}
    def  quiz(self):
        fruit1=random.choice(list(self.fruits.keys()))
        ans=input("enter the color of "+" "+fruit1+" ").strip().lower()
        if ans == self.fruits[fruit1]:
            print("correct")
        else:
            print("wrong try again")
q=fruitquiz()
q.quiz()