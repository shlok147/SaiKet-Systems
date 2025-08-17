import random as rd

start = True
win = False
how_long =10
remaining_chance = 10

def main():
    print("---Welcome Guess the Number Game---\n")
    print(f"Guess Number between 1 to {how_long}.\nif the you are true then you win Game. \nyou have 10 chances to Guess Number.")
    
    Computer_Generated_Number = rd.randint(1,how_long)
    # print(Computer_Generated_Number)
    
    while start :
            try:
                User_Guess_Number = int(input("Guess Number : "))
                check_number(User_Guess_Number,Computer_Generated_Number)
            except:
                print("Please Enter Number only.")
            
    
def check_number(User,Computer):
    global win,start
    if User==Computer :
        win=True
    if win : 
        print("🙂Over Power You guess correct\n")
        start= False
        return
    check_position(User,Computer)
    update_chance()
    

def update_chance():
    global start,remaining_chance
    remaining_chance-=1  
    if remaining_chance == 0 :
        print("Game over!! \nBetter Luck for next Time.\n")
        start = False
        return
    print(f"Your Remaining chance is :{remaining_chance}\n")
    
def check_position(number,guessed):
    diff = abs(number-guessed)
    if remaining_chance == 1:
        if guessed+5>number and number>guessed-5:
            print(f"Opps You are too much close number is {guessed}\n")
        else:
            print(f"Sorry you lose game Your number is {number}, and random Number is {guessed}\n")
    else:
        if number > guessed:
            if diff <= 5:
                print("You're very close! Within range of 5.\n")
            elif diff <= 10:
                print("Close! Within range of 10. Try a lower value.\n")
            else:
                print("Your guess is too high.\n")
        elif number < guessed:
            if diff <= 5:
                print("You're very close! Within range of 5.\n")
            elif diff <= 10:
                print("Close! Within range of 10. Try a higher value.\n")
            else:
                print("Your guess is too low.\n")

if __name__=="__main__":
    main()