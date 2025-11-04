import time
def waitprint(*args, **kwargs):
    """Print the message and wait for the user to press Enter."""
    print(*args, **kwargs)
    input("")
ye=False
while not ye:
    print("Get ready...")
    print("")
    time.sleep(2)
    req=7.5
    req2=75
    start=time.time()
    pressed=0
    last=start
    for i in range(req2):
        press=input("SPAM ENTER!")
        current=time.time()
        if current-last<0.03:
            waitprint("Cheater...")
            exit()
        pressed+=1
        last=current
    if time.time()-start>req:
        break
    end=time.time()
    reaction=end-start
    if pressed>=req2 and reaction<=req:
        waitprint("... You grabbed the pouch...")
    else:
        waitprint("You bled out...")
        HP=0
        waitprint("HP:",HP)
    re=input("Wanna try again?")
    print("")
    if re=="Y" or re=="YES":
        waitprint("Alright.")
    elif re=="N" or re=="NO":
        waitprint("Ok, bye then.")
        exit()
    else:
        waitprint("It's a yes or no question bro...")

