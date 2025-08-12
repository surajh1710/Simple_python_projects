new_member = "y"
main_lot = {}
print("Welcome to the Blind Auction!")
while new_member=="y":
    name=input("What is your name? ")
    price=float(input("What is the bid amount? "))
    new_member=input("Are there any other bidders? (y/n) ")
    main_lot[name] = price
    for i in main_lot.values():
        highest_bidder = max(main_lot, key=main_lot.get)
        highest_bid = main_lot[highest_bidder]
        
    if new_member == "n":
        print("Thank you for participating!")
        print(f"The highest bidder is {highest_bidder} with a bid of ${highest_bid}")



