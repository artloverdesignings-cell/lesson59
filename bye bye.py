valid = False
while not valid: #using nested while loop
    try:
        n=int(input("Enter a number: "))
        #enter a even number
        while n%2==0:

            print("happy birthday!")
        valid = True
    except ValueError:
        print("Invalid")