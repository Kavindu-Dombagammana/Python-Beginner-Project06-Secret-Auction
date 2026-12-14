import art
import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')



print(art.logo)

run_auction = True
auction_data = {}
while run_auction:
    # TODO-1: Ask the user for input
    user_name = input("What is your name ? : ")
    user_bid = int(input("What's your bid ? : $"))

    # TODO-2: Save data into dictionary {name: price}
    auction_data[user_name] = user_bid
    
    # TODO-3: Whether if new bids need to be added
    more_bidders = input("Are there any other bidders? Type 'Yes' or 'No'. \n").lower()
    if more_bidders == "no":
        run_auction = False
    clear_screen()
# TODO-4: Compare bids in dictionary
biggest_bid = 0
bidder_name = ""
for key in auction_data:    
    if auction_data[key] > biggest_bid:
        biggest_bid = auction_data[key]
        bidder_name = key
 
print(f"The Winner is {bidder_name} with a bid of ${biggest_bid} ")