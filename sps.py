import random
print("ROCK PAPER SCISSORS GAME")
options=["rock","paper","scissors"]
user =input("Enter your choice: ").lower()
computer=random.choice(options)
print("Computer: ",computer)
#TIE CASE
if user==computer:
    print("IT IS A TIE.")
#USER WIN CASES
elif user=="rock" and computer=="scissors":
    print("YOU WIN.")
elif user=="paper" and computer=="rock":
    print("YOU WIN.")
elif user == "scissors" and computer=="paper":
    print("YOU WIN.")
#COMPUTER WIN CASES
elif user=="scissors" and computer =="rock":
    print("COMPUTER WINS.")
elif user=="rock" and computer =="paper":
    print("COMPUTER WINS.")
elif user=="paper" and computer=="scissors":
    print("COMPUTER WINS.")

#INVALID CASE
else:
    print("INVALID INPUT.")