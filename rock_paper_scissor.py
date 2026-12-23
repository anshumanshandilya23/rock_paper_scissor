import random

move_01 = random.choice(["rock" , "paper" , "scissor"])

move_02 = input("Enter your choice: ").lower()

print(f"Computer choice is {move_01}")

if move_01 == move_02:
    
    print("it's a draw!!")

elif move_01 == "rock" and move_02 == "paper":
    
    print("you won!!!")

elif move_01 == "paper" and move_02 == "rock":
    
    print("computer won!!!!")

elif move_01 == "paper" and move_02 == "scissor":
    print("you wonn!!!!")
    
elif move_01 == "scissor" and move_02 == "paper":
    print("computer wonn!!!!")
    
elif move_01 == "scissor" and move_02 == "rock":
    print("you wonn!!!!")
    
elif move_01 == "rock" and move_02 == "scissor":
    print("computer won!!!")
    
else:
    print("invalid input!!")