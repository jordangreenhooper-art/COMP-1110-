def inventory():
    """Shows user 5 options, one to assign a weapon, discard an item, see current items and stats, select potions, aand close inventory.
    User uses 1 to five as inputs """
    global inventorySlots, currentWeapon, health, xp, damage, strength, max_health, hero_lvl
    while True:
        mainInput = input(
            f"What do you want to do?\n"
            f"1 to change/assign main weapon.\n"
            f"2 to discard an item. \n"
            f"3 to see your current items and stats. \n"
            f"4 to select a potion. \n"
            f"5 to close inventory\n").strip()

        if mainInput == "1":  # assign main weapon
            while True:
                weaponInput = input(
                    f"Your current options are: \n"
                    f"Press 1 to assign weapon from Weapon Slot 1: {inventorySlots["slotWeapon1"]["Name"]} \n"
                    f"Press 2 to assign weapon from Weapon Slot 2: {inventorySlots["slotWeapon2"]["Name"]} \n")
                if weaponInput != "1" and weaponInput != "2":
                    print(f"Unknown command, please try again\n\n")
                    continue
                elif weaponInput == "1":
                    if inventorySlots["slotWeapon1"]["Name"] == "Empty":
                        currentWeapon = bareKnuckles
                        damage = strength + currentWeapon["weaponPower"]

                    else:
                        currentWeapon = inventorySlots["slotWeapon1"]
                        damage = strength + currentWeapon["weaponPower"]

                elif weaponInput == "2":
                    if inventorySlots["slotWeapon2"]["Name"] == "Empty":
                        currentWeapon = bareKnuckles
                        damage = strength + currentWeapon["weaponPower"]
                    else:
                        currentWeapon = inventorySlots["slotWeapon2"]
                        damage = strength + currentWeapon["weaponPower"]
                print(f"You have selected {currentWeapon["Name"]}")
                break

        elif mainInput == "2":  # discard item
            while True:
                disInput = input(
                    f"Which item do you want to discard? \n"
                    f"1 for Weapon slot 1: {inventorySlots["slotWeapon1"]["Name"]} \n"
                    f"2 for Weapon slot 2: {inventorySlots["slotWeapon2"]["Name"]} \n"
                    f"3 for Potion Slot 1: {inventorySlots['slotPotion1']['Name']} \n"
                    f"4 for Potion Slot 2: {inventorySlots['slotPotion2']['Name']} \n"
                    f"5 for Potion Slot 3: {inventorySlots['slotPotion3']['Name']} \n"
                    f"Press C to close \n"
                ).strip().lower()

                if disInput == "1":
                    if inventorySlots["slotWeapon1"]["Name"] == "Empty":
                        print("This is slot is currently empty")
                    else:
                        if currentWeapon is inventorySlots["slotWeapon1"]:
                            currentWeapon = bareKnuckles
                            damage = strength + currentWeapon["weaponPower"]
                        inventorySlots["slotWeapon1"] = dict(empty)
                    break

                elif disInput == "2":
                    if inventorySlots["slotWeapon2"]["Name"] == "Empty":
                        print("This is slot is currently empty")
                    else:
                        if currentWeapon is inventorySlots["slotWeapon2"]:
                            currentWeapon = bareKnuckles
                            damage = strength + currentWeapon["weaponPower"]
                        inventorySlots["slotWeapon2"] = dict(empty)
                    break
                elif disInput == "3":
                    if inventorySlots["slotPotion1"]["Quantity"] == 0:
                        print("This is slot is currently empty")
                    else:
                        inventorySlots["slotPotion1"]["Quantity"] = 0
                    break
                elif disInput == "4":
                    if inventorySlots["slotPotion2"]["Quantity"] == 0:
                        print("This is slot is currently empty")
                    else:
                        inventorySlots["slotPotion2"]["Quantity"] = 0
                    break
                elif disInput == "5":
                    if inventorySlots["slotPotion3"]["Quantity"] == 0:
                        print("This is slot is currently empty")
                    else:
                        inventorySlots["slotPotion3"]["Quantity"] = 0
                    break
                elif disInput == "c":
                    break
                else:
                    print(f"Unknown command, please try again\n\n")
                    continue

        elif mainInput == "3":  # see current items
            print(
                f"Weapon Slot 1: {inventorySlots["slotWeapon1"]["Name"]}. Press 1 for further details. \n"
                f"Weapon Slot 2: {inventorySlots["slotWeapon2"]["Name"]}. Press 2 for further details. \n"
                f"Potion Slot 1: {inventorySlots["slotPotion1"]["Name"]}. Press 3 for further details. \n"
                f"Potion Slot 2: {inventorySlots["slotPotion2"]["Name"]}. Press 4 for further details. \n"
                f"Potion Slot 3: {inventorySlots["slotPotion3"]["Name"]}. Press 5 for further details. \n"
                f"Stats: Health: {health}/{max_health} Strength: {strength} Current XP: {xp}\n"
                f"Press \"C\" to close \n\n"
            )
            while True:

                detInput = input("Press option: ").strip()
                if detInput.lower() == "c":
                    break
                elif detInput == "1":
                    selectedItem = inventorySlots["slotWeapon1"]

                elif detInput == "2":
                    selectedItem = inventorySlots["slotWeapon2"]

                elif detInput == "3":
                    selectedItem = inventorySlots["slotPotion1"]

                elif detInput == "4":
                    selectedItem = inventorySlots["slotPotion2"]

                elif detInput == "5":
                    selectedItem = inventorySlots["slotPotion3"]

                else:
                    print(f"Unknown command, please try again\n\n")
                    continue

                if selectedItem["Name"] == "Empty":
                    print("There is no item in this slot")

                else:
                    for key, value in selectedItem.items():
                        print(f"{key}: {value}")
        elif mainInput == "4":  # potion selection
            print(
                f"You currently have: \n"
                f"1 for {inventorySlots["slotPotion1"]["Name"]} x {inventorySlots["slotPotion1"].get("Quantity", 0)}\n"
                f"2 for {inventorySlots["slotPotion2"]["Name"]} x {inventorySlots["slotPotion2"].get("Quantity", 0)}\n"
                f"3 for {inventorySlots["slotPotion3"]["Name"]} x {inventorySlots["slotPotion3"].get("Quantity", 0)}\n"
                f"Press \"C\" to close \n\n"
            )
            secInput = input("Press option: ").strip().lower()
            if secInput == "c":
                continue
            elif secInput == "1":
                potion = inventorySlots["slotPotion1"]
            elif secInput == "2":
                potion = inventorySlots["slotPotion2"]
            elif secInput == "3":
                potion = inventorySlots["slotPotion3"]
            else:
                print("Unknown command, please try again")
                continue

            if potion["Quantity"] <= 0:
                print("No potions left to use...")
                continue
            else:
                if "Health restored" in potion:
                    if health >= max_health:
                        print("Your health is already full.")
                        continue
                    health = min(health + potion["Health restored"],
                                 max_health)  #if health is 7, max health is 10, and you restore 5, you cap health restored to max so health is not higher than max
                    print(f"Health: {health}/{max_health}")
                elif "Experience gained" in potion:
                    xp += potion["Experience gained"] 
                    lvl_up()
                potion["Quantity"] -= 1

        elif mainInput == "5":  # leaving inventory
            print("Leaving inventory...")
            break

        else:
            print(f"Unknown command, please try again\n\n")
            continue
