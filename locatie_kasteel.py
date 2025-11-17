def start(state):
    print("Je staat voor een oud kasteel. De poort staat op een kier.")
    print("1. Ga naar binnen")
    print("2. Ga terug naar het dorp")
    print("3. Zoek rond de muren")

    keuze = input("> ")

    if keuze == "1":
        print("Binnen vind je een kist met goud!")
        state["goud"] += 20
        return "kasteel"
    elif keuze == "2":
        return "dorp"
    elif keuze == "3":
        print("Een wachter ziet je! Je moet vluchten en raakt gewond.")
        state["gezondheid"] -= 20
        return "bos"
    else:
        print("Je twijfelt en blijft buiten staan.")
        return "kasteel"
