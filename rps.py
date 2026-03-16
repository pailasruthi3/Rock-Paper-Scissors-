rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game=[rock,paper,scissors]
a=int(input("what do you choose? type 0 for rock, 1 for paper,2 for scissors"))
if a>=0 and a<=2:
    print(game[a])


import random
c=random.randint(0,2)
print("compuer chose:")
print(game[c])
if a==0 and c==2:
    print("i won!")
elif c>=3 and a<0:
        print("type invalid!")
elif a == 0 and c == 2:
        print("i win")
elif c==0 and c==2:
    print("yoou ;ose")
elif c>a:
    print("i lose")
elif a>c:
    print("you win")
elif c==a:
    print("draw")
elif a>c:
    print("you win")
else:
    print("nothing")
