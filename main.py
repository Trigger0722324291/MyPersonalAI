# MyPersonalAI Application
print("===================================")
print("       WELCOME TO MyPersonalAI")
print("===================================")

izina = input("Witwa nde? ")

print("\nMuraho", izina, "!")
print("Ndi MyPersonalAI, umufasha wawe.")

while True:
    print("\n--- MENU YA MyPersonalAI ---")
    print("1. Kuganira na AI")
    print("2. Gufasha mu kazi ka Office")
    print("3. Gusohoka")

    amahitamo = input("\nHitamo (1, 2 cyangwa 3): ")

    if amahitamo == "1":
        ikibazo = input("Mbwira icyo ushaka kumenya: ")
        print("Nakiriye ikibazo cyawe:", ikibazo)
        print("Tuzahuza AI kugira ngo itange igisubizo.")

    elif amahitamo == "2":
        print("\nMurakaza neza muri Office Assistant!")
        print("1. Kwandika ibaruwa")
        print("2. Gutegura CV")
        print("3. Gufasha muri Excel")
        print("4. Gusubira inyuma")

        akazi = input("Hitamo serivisi: ")

        if akazi == "1":
            print("Tugiye gutegura ibaruwa.")
        elif akazi == "2":
            print("Tugiye gutegura CV.")
        elif akazi == "3":
            print("Tugiye gufasha muri Excel.")
        else:
            print("Subiye kuri menu nkuru.")

    elif amahitamo == "3":
        print("Murakoze gukoresha MyPersonalAI!")
        break

    else:
        print("Ihitamo si ryo. Ongera ugerageze.")
