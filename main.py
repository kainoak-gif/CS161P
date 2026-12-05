
### Black jack Game
### This is a blackjack game in which you play against they computer. 
### Kimo Kainoa
### 12/03/26


# The player is given $100 to bet
# First ask the player for their name
from random import randint

name = input("What is your name? ")
print("Welcome "+ name +" to the Black Jack Game")

#Player is given $100 to start
balance = 100
print("You have $100")
wins = 0
loses = 0
ties = 0
cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]

play = "yes"

while play == "yes" and balance > 0:

#Then asks the player how much they would like to bet
    bet = input("How much would you like to bet? $")

    while not bet.isdecimal() or int(bet) > balance or int(bet) <= 0:
        print("No you can't do that")
        bet = input("Enter an amount you have: $")

    bet = int(bet)
    print("You have bet $" + str(bet))

#cards are dealt to the player
    player = []
    player.append(cards[randint(0, 12)])
    player.append(cards[randint(0, 12)])

#cards are dealt to the dealer
    dealer = []
    dealer.append(cards[randint(0, 12)])
    dealer.append(cards[randint(0, 12)])

#total value for players and dealers
    player_total = sum(player)
    dealer_total = sum(dealer)

#whats happens if theres an ace
    if player_total > 21 and 11 in player:
        player[player.index(11)] = 1
        player_total = sum(player)

    if dealer_total > 21 and 11 in dealer:
        dealer[dealer.index(11)] = 1
        dealer_total = sum(dealer)

    print(name + " has: " + str(player))
    print("Your total: " + str(player_total))
    print("Dealer's first card: " + str(dealer[0]))

#checks for a blackjack
    if player_total == 21 and dealer_total == 21:
        print("It's a tie!")
        ties += 1

    elif player_total == 21:
        print("Blackjack, you want to win more money?")
        balance += bet
        wins += 1

    elif dealer_total == 21:
        print("Damn you suck, bet more")
        balance -= bet
        loses += 1

    else:
#players choices to hit or stand
        choice = ""

        while player_total < 21 and choice != "stand":
            choice = input("Hit or stand? ")

            if choice == "hit":
                player.append(cards[randint(0, 12)])
                player_total = sum(player)

                if player_total > 21 and 11 in player:
                    player[player.index(11)] = 1
                    player_total = sum(player)

                
                print(name + " has: " + str(player_total))

            elif choice == "stand":
                print(name + " stands with: " + str(player))

            else:
                print("hit or stand, not " + choice)

#dealer's turn, stands on 17 or higher, hits on 16 or lower
        if player_total <= 21:
            while dealer_total < 17:
                dealer.append(cards[randint(0, 12)])
                dealer_total = sum(dealer)

                if dealer_total > 21 and 11 in dealer:
                    dealer[dealer.index(11)] = 1
                    dealer_total = sum(dealer)

#determines whos the winner
        if player_total > 21:
            print("don't worry, the house is rigged")
            balance -= bet
            loses += 1

        elif dealer_total > 21:
            print("You win. Bet more money next round")
            balance += bet
            wins += 1

        elif player_total > dealer_total:
            print("It payed off, heres your money")
            balance += bet
            wins += 1

        elif player_total < dealer_total:
            print("Hahaha, gimme your money. Do you want it back?")
            balance -= bet
            loses += 1

        else:
            print("Almost, but you tied")
            ties += 1

    print("Dealer's has: " + str(dealer_total))
    print("You have $" + str(balance) + " left")
    print("___________________________")

#asks if they player would want to play again
    if balance > 0:
        play = input("Do you want to play again? (yes/no) ")

        while play != "yes" and play != "no":
            play = input("Enter yes or no not " + play + ": ")

    else:
        print("You broke, go home")

#When the player ends the game, it list out its stats.
print("See ya " + name + ", thanks for playing")
print("You won " + str(wins) + " times, congratulations")
print("You lost " + str(loses) + " times, you might want to stop")
print("You tied " + str(ties) + " times. So close")
print("Final balance: $" + str(balance))
