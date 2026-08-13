tasks=[]
def rem():
    tasks.pop(edit)
    print(tasks)
while True:
    user=int(input('do you want to add/ view/ remove/ quit? type 1, 2, 3, 4 for your preference.'))
    if user==1:
        add=input("type your addition:")
        tasks.append(add)
        print(tasks)
    elif user==2:
        print(tasks)
    elif user==3:
        edit=int(input("what do you want to remove? the item indexing starts from zero.:"))
        if edit<len(tasks):
            rem()
        else:
            print("you don't have that many items. try again.")
            edit=int(input("what do you want to remove? the item indexing starts from zero.:"))
            rem()
    else:
        print("thank you for using the program")
        break