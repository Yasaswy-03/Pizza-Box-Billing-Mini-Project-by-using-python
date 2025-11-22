print("Welcome to Pizza Box")
small = 100
medium = 200
large = 300
extra_cheese = 20
name = str(input("Enter your name :"))
print("Small pizza : 1 , Medium pizza : 2 , Large pizza : 3")
choice = int(input("Enter your choice :"))
quantity = int(input("Enter quantity : "))
pepperoni = int(input("Enter 1 for pepporoni or if not enter 0 : "))
extra_cheese = int(input("Enter 1 for cheese or if not enter 0 :"))

if choice == 1 :
    print(f"You have ordered {quantity} small pizza")
    if pepperoni == 1 : 
       print("Thanks for adding pepporoni")
       pepperoni_small = 30
       cash = quantity * small + pepperoni_small
       if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * small + pepperoni_small + extra_cheese
            print(f"You have to pay {cash}")
       else : 
           cash = quantity * small + pepperoni_small 
           print(f"You have to pay {cash}")       
    else :
        cash = quantity * small    
        if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * small + extra_cheese
            print(f"You have to pay {cash}")
        else : 
           cash = quantity * small 
           print(f"You have to pay {cash}")    
           
elif choice == 2 :
    print(f"You have ordered {quantity} medium pizza")
    if pepperoni == 1 : 
       print("Thanks for adding pepporoni")
       pepperoni_medium = 40
       cash = quantity * medium + pepperoni_medium
       if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * medium + pepperoni_medium + extra_cheese
            print(f"You have to pay {cash}")
       else : 
           cash = quantity * medium + pepperoni_medium 
           print(f"You have to pay {cash}")       
    else :
        cash = quantity * medium    
        if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * medium + extra_cheese
            print(f"You have to pay {cash}")
        else : 
           cash = quantity * medium 
           print(f"You have to pay {cash}")             

elif choice == 3 :
    print(f"You have ordered {quantity} large pizza")
    if pepperoni == 1 : 
       print("Thanks for adding pepporoni")
       pepperoni_large = 40
       cash = quantity * large + pepperoni_large
       if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * large + pepperoni_large + extra_cheese
            print(f"You have to pay {cash}")
       else : 
           cash = quantity * large + pepperoni_large 
           print(f"You have to pay {cash}")       
    else :
        cash = quantity * large    
        if extra_cheese == 1:
            extra_cheese = 20
            cash = quantity * large + extra_cheese
            print(f"You have to pay {cash}")
        else : 
           cash = quantity * large 
           print(f"You have to pay {cash}")             

else :
    print("You haven't selected any option")         

print(f"Thanks for choosing Pizza box {name}")        
            