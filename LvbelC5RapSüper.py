import random

def fortune():
    random_fortune = random.randint(1 , 9)
    if random_fortune == 1:
        return "Don't pursue happiness – create it."
    elif random_fortune == 2:
        return "All things are difficult before they are easy."
    elif random_fortune == 3:
        return "The early bird gets the worm, but the second mouse gets the cheese."
    elif random_fortune == 4:
        return "Someone in your life needs a letter from you."
    elif random_fortune == 5:
        return "Don't just think. Act!"
    elif random_fortune == 6:
        return "Your heart will skip a beat."
    elif random_fortune == 7:
        return "he fortune you search for is in another cookie." 
    elif random_fortune == 8:
        return "Help! I'm being held prisoner in a Chinese bakery!"
        
print(fortune())
# Fortune Teller Program