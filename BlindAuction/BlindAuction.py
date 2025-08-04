auction = {}
blind_auction = True

while blind_auction:
    name = input("What is your name? ")
    bid = int(input("What is your bid? "))

    auction[name] = bid

    bidders = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    if bidders == "yes":
        print("\n" * 100)
    if bidders == "no":
        blind_auction = False

highest_bidder = max(auction, key=auction.get)
highest_bid = auction[highest_bidder]

print(f"Highest bid was: {highest_bid} by {highest_bidder}")