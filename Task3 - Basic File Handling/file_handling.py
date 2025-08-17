import os
import time
import sys

file_name = """"""
change = ""
replace = ""
start = True

def time_delay():
    time.sleep(0)

def main():
    global file_name
    while start:
        file_name = input("Enter file : ").strip()
        if """.txt""" not in file_name:
            file_name+=""".txt"""
        print(file_name)
        check_file_present(file_name)

def check_file_present(file_name):
    if (os.path.exists(file_name)):
        print("File is Present openning it...\n")
        time_delay()
        open_file(file_name)
    else:
        print("File is not found    Back to Start.\n")
        time_delay()
        main()

def open_file(file_name):
    with open(file_name) as f :
        print("File Opened getting data..\n")
        time_delay()
        data = f.read()
        if data!="":
            print("---Your file Data---\n\nStart:--\n")
            print(data)
            print("\n--:End data\n")
            change_data(data)
        else:
            print("In this file have nothing data returning to the back..\n")
            time_delay()

def change_data(data):
    global change

    change = " "+input("Which Word want to change :").strip()+" "

    print("\nCounting Word in Your file data...\n")
    time_delay()
    num = count_word(data,change)
    if num == 0:
        print(f"{change} present in file Count : {num} \nso no can't make change file \nTry another Word :: \n")
        change_data(data)
    else:
        print(f"\"{change}\" present in file Count : {num} \nSO Now enter What replace by {change}\n")
        replace_word(num,change,data)

def replace_word(count,change,data):
    global replace
    replace = " "+input("Enter new Word : ").strip()+" "
    print(f"\nTotal make change is : {count}\n")
    get = confirmation("Data")
    if get :
        print("Data changing...\n")
        time_delay()
        make_chnage(change,replace,data)
    else:
        print("No problem...\nextting..\n")
        time_delay()
    
def confirmation(where):
    check = input(f"Are you sure Would to make changes in {where}  ? (y or n) : ").lower()
    if check == 'y':
        return True
    elif check == 'n':
        return False
    else:
        print("Enter only one : \"y\" or \"n\" \n")
        confirmation()
    
def make_chnage(change,replace,data):
    updated_data = data.replace(change,replace)
    print(f"\nchanged data \nCheck it :-\n{updated_data}\n")
    print("Data changed!!\n")
    get = confirmation("File")
    if get:
        print("Changing in file...")
        time_delay()
        change_file(updated_data)
    else:
        print("No problem...\nextting..\n")
        time_delay()

def change_file(data):
    print(data)
    global file_name,start

    with open(file_name,"w") as f:
        f.write(data)
    print("\nData change Successfully in file make sure you check it.. \ngood bye...\n")
    sys.exit()
        
def count_word(data,word):
    count = data.count(word)
    return count

if __name__ == "__main__":
    main()