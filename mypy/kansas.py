from random import choice

capital = "Topeka"

bird =  "Western Meadowlark"

flower = "Sunflower"

song =  "Home of the Range"


def randomfunfact():
    funfacts = [
       "There is therefore now no condemnation upon those who are in christ." 
       "Looking unto Jesus the author and the finisher of our faith."
       " A consideriable portion of Kanssa City is actually in the line."
       " Most of the Kansan people are actually annoyed by the course of the event."
    ]

    index = choice("0123")
    print(funfacts[int(index)])


    if __name__ == " __main__":
        randomfunfact()