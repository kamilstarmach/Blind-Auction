🕶️ Blind Auction (Python Project)
Description
This is a simple Python program that simulates a blind auction, where each participant submits a bid in secret. At the end, the program announces the highest bidder and their bid amount.

🔧 How It Works
The program runs a loop asking each user for:

Their name

Their bid amount

It then asks if there are any other bidders:

If yes, the screen is "cleared" using print("\n" * 100) to simulate secrecy.

If no, the auction ends.

Once all bids are collected, the program identifies the highest bid and prints out the winner.

🖥️ How to Run
Make sure you have Python installed. Then simply run the script:

bash

python auction.py
You can also run it using any Python IDE like PyCharm, VSCode, or an online compiler like Replit.

📦 Requirements
Python 3.6 or higher

No external libraries required

📋 Example Output
pgsql

What is your name? Alice
What is your bid? 120
Are there any other bidders? Type 'yes' or 'no': yes

What is your name? Bob
What is your bid? 150
Are there any other bidders? Type 'yes' or 'no': no

Highest bid was: 150 by Bob

✍️ Author
This project was created as part of learning Python and working with loops, conditionals, dictionaries, and user input.

