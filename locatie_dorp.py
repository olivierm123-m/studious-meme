def start(state):
    print("Je komt aan in een rustig dorp. Er is een herberg en een pad naar het kasteel.")
    print("1. Bezoek de herberg (kost 5 goud)")
    print("2. Ga naar het kasteel")
    print("3. Keer terug naar het bos")

    keuze = input("> ")

    if keuze == "1":
        if state["goud"] >= 5:
            print("Je rust uit in de herberg. Je voelt je verfrist!")
            state["energie"] = 50
            state["gezondheid"] += 20
            state["goud"] -= 5
        else:
            print("Je hebt niet genoeg goud.")
        return "dorp"
    elif keuze == "2":
        return "kasteel"
    elif keuze == "3":
        return "bos"
    else:
        print("Je blijft wat rondhangen in het dorp.")
        return "dorp"