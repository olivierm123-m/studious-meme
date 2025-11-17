def start(state):
    print("Je betreedt een donkere grot. Je hoort geluiden diep vanbinnen...")
    print("1. Onderzoek de grot verder")
    print("2. Ga terug naar het meer")
    print("3. Rust uit")

    keuze = input("> ")

    if keuze == "1":
        print("Je vindt een schatkist, maar een vleermuis schrikt je af!")
        state["goud"] += 30
        state["gezondheid"] -= 10
        return "grot"
    elif keuze == "2":
        return "meer"
    elif keuze == "3":
        print("Je rust uit, maar de kou trekt aan je energie.")
        state["energie"] -= 5
        state["gezondheid"] += 5
        if state["energie"] <= 0:
            print("Je valt flauw in de grot...")
            return "einde"
        return "grot"
    else:
        print("Je blijft luisteren naar het druppelen van water.")
        return "grot"
