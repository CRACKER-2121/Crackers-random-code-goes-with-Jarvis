
count = 3
while count >0:

        operator = input("Enter operator name:")
        access_code = input("Enter access code:")
        if operator == "Jude" and access_code == "5833":
            print("access granted welcome Jude")
            break
        else:
            count-=1
            print("you have", count, "attempts left before i taze you lil cracka:")
if count == 0:
    print("WOMP YOUR GETTING TAZED NOW LIL CRACKA")

