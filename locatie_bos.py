def start(state):
    print("Je staat in een donker bos. Paden leiden naar het dorp en het meer.")
    print("1. Ga naar het dorp")
    print("2. Ga naar het meer")
    print("3. Zoek naar eetbare bessen")

    keuze = input("> ")

    if keuze == "1":
        return "dorp"
    elif keuze == "2":
        return "meer"
    elif keuze == "3":
        print("Je vindt wat bessen en eet ze. Je voelt je iets beter.")
        state["gezondheid"] += 10
        state["energie"] += 5
        return "bos"
    else:
        print("Je doet niets en rust even uit.")
        state["energie"] += 2
        return "bos"
