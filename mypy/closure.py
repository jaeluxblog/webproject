# closure have access to it function after the parent function is returned

def parent_function(person, coins):
    #coins = 3

    def play_game():
        nonlocal coins
        coins -= 1

    if coins > 1:
        print("\n" + person + " has " + str(coins) + " coins left.")

    elif  coins == 1:
        print("\n" + person + " has " + str(coins) + " coins left.")
    else:
        print("\n" + person + " is out of coins.")

    return play_game
jimmy = parent_function("Jimmy", 3)
jenny = parent_function("Jenny", 6)

jimmy()
jimmy()

jenny()
   
        
