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
import random
a=True
while a==True:
    
    user=int(input("What do you choose Type 0 for rock, 1 for paper and 2 for scissors: "))
    list1=[rock,paper,scissors]
    print(list1[user])
    comp=random.randint(0,2)
    comp_choice=list1[comp]
    print("Computer chose:")
    print(comp_choice)
    if user==comp:
        print("draw")
    elif user==0 and comp==2:
        print("you win")
    elif user==2 and comp==0:
        print("you lose")
    elif user>comp:
        print("You win")
    elif user<comp:
        print("You lose")
    else:
        print("invalid choice")
    play_again=int(input("Do you want to play again 1 for yes and 0 for no:"))
    if play_again==0:
        print("Thank you for playing this game")
        a=False
    elif play_again==1:
        print("\n"*20)1