game = str(input("Do you wanna play? y/n"))
if game == "y":
    game = True
elif game == "n":
    print("No")
else:
    print("Invalid format")

while game == True:

    Poeng = 6

    froga1 = '''
    1. Vem räknas som världens första programmerare?

    a) Grace Hopper
    b) Ada Lovelace
    c) Margaret Hamilton
    '''
    froga1answer = "b"
    max1 = True
    while True:
        print(froga1)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga1answer:
            print("Correct answer")
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue

    froga2 = '''
    2. Vad användes hålkort till under 1900-talet?

    a) För att spela musik
    b) För att programmera de första datorerna
    c) För att lagra fotografier
    '''
    froga2answer = "b"
    max1 = True
    while True:
        print(froga2)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga2answer:
            print("Correct answer")
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue


    froga3 = '''
    3. Vilken dator användes under andra världskriget för avancerade beräkningar?

    a) Macintosh
    b) ENIAC
    c) Commodore 64
    '''
    froga3answer = "b"
    max1 = True
    while True:
        print(froga3)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga3answer:
            print("Correct answer")
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue


    froga4 = '''
    4. Vilken roll hade Margaret Hamilton på NASA?

    a) Hon designade raketmotorerna
    b) Hon var astronaut på Apollo 11
    c) Hon ledde mjukvaruutvecklingen för Apollo-programmet
    '''
    froga4answer = "c"
    max1 = True
    while True:
        print(froga4)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga4answer:
            print("Correct answer")
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue


    froga5 = '''
    5. Vilka två företag bidrog starkt till PC-revolutionen på 1970- och 80-talet?

    a) IBM och Google
    b) Apple och Microsoft
    c) Nokia och Sony
    '''
    froga5answer = "b"
    max1 = True
    while True:
        print(froga5)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga5answer:
            print("Correct answer")
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue


    froga6 = '''
    6. Vilket av följande är inte ett programmeringsspråk men ändå viktigt för webbutveckling?

    a) JavaScript
    b) HTML och CSS
    c) Python
    '''
    froga6answer = "b"
    max1 = True
    while True:
        print(froga6)
        usertry = str(input("Whats the Answer?"))
        if usertry == froga6answer:
            print("Correct answer")
            print("You got", Poeng, "/6 correct")
            game = False
            break
        else:
            print("false answer")
            if max1 == True:
                Poeng = Poeng - 1
                max1 = False
            continue

