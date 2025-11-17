import locatie_bos
import locatie_dorp
import locatie_kasteel
import locatie_meer
import locatie_grot


state = {
    "gezondheid": 100,
    "energie": 50,
    "goud": 10,
    "inventaris": []
}


huidige_locatie = "bos"
spel_actief = True


def toon_status():
    print("\n--- STATUS ---")
    print(f"Gezondheid: {state['gezondheid']}")
    print(f"Energie:    {state['energie']}")
    print(f"Goud:       {state['goud']}")
    print(f"Inventaris: {state['inventaris']}")
    print("--------------\n")



while spel_actief:
    toon_status()

    if huidige_locatie == "bos":
        volgende = locatie_bos.start(state)
    elif huidige_locatie == "dorp":
        volgende = locatie_dorp.start(state)
    elif huidige_locatie == "kasteel":
        volgende = locatie_kasteel.start(state)
    elif huidige_locatie == "meer":
        volgende = locatie_meer.start(state)
    elif huidige_locatie == "grot":
        volgende = locatie_grot.start(state)
    elif huidige_locatie == "einde":
        print("\nJe avontuur is voorbij!")
        break
    else:
        print("Onbekende locatie!")
        break

    
    huidige_locatie = volgende

    
if state["gezondheid"] <= 0:
        print("\nJe bent gestorven... het avontuur eindigt hier.")
        spel_actief = False
 