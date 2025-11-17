def start(state):
    print("Je komt bij een helder meer.")
    print("1. Drink van het water")
    print("2. Zwem naar de overkant (gevaarlijk!)")
    print("3. Ga terug naar het bos")

    keuze = input("> ")

    if keuze == "1":
        print("Het water verfrist je!")
        state["energie"] += 10
        return "meer"
    elif keuze == "2":
        print("Het water is ijskoud. Je verliest energie, maar vindt een grot aan de overkant.")
        state["energie"] -= 15
        return "grot"
    elif keuze == "3":
        return "bos"
    else:
        print("Je zit stil bij het water en denkt na.")
        state["energie"] += 1
        return "meer"
