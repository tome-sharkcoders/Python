#f{}  print(f" tens {var} pães")
#f{}  print("a soma de {} e {} é {}",format(a,b,a+b))

Speed = int(input("What's your speed currently?"))
Price = Speed * 2
SpareSpeed = Speed - 80
if Speed >= 80:
    print (f"You are going {SpareSpeed} Km too fast. Your fine costs {Price} dollars. Its Serious!")
elif Speed >= 100:
    print (f"YOU ARE GOING {SpareSpeed} Km TOO FAST! YOUR FINE COSTS {Price} DOLLARS. IT'S VERY SERIOUS!!!")
else:
    print ("You are within the speed limit. Have a nice trip.")