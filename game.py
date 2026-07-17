import random
computer = random.choice([1,0,-1])
youstr = input("Enter your Choice:")
youdict = {"rock":1, "paper":0, "scissors":-1}
reversedict = {1 :"rock" , 0:"paper", -1:"scissors"}
you = youdict[youstr]
print(f"you chose {reversedict[you]}\ncomputer chose {reversedict[computer]}")
if(computer==you):
    print("DRAW!! try again!")
else:
    if(computer==1 and you==0):
        print("YOU won!")
    elif(computer==1 and you==-1):
        print("COMPUTER won!!")
    elif(computer==0 and you==1):
        print("COMPUTER won!")
    elif(computer==0 and you==-1):
        print("YOU won!")
    elif(computer==-1 and you==0):
        print("COMPUTER Won!")
    elif(computer==-1 and you==1):
        print("YOU won!")
    else:
        print("SOMETHING WENT WRONG!!!!")