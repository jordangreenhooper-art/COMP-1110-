def offer_weapon(found):
    """Shows a found weapon and lets the player keep it, swap it for one they carry, or leave it.
    Returns True if the player took it, False if they left it."""
    global currentWeapon, damage
    print (label(found))
    free_slot = None
    for slot in ("slotWeapon1", "slotWeapon2"):
        if inventorySlots[slot]["Name"] == "Empty":
            free_slot = slot
            break
    if free_slot is not None:

        while True:
            answer = input("Do you want to keep it? Y/N\n").strip().lower()
            if answer == "y":
                inventorySlots[free_slot] = dict(found)  # dict so it does not mess up with original durability
                print(
                    f"{found["Name"]} has been added to weapon slot {free_slot[-1]}. If you want to use it go to inventory and equip it as main weapon")  #[-1] takes last digit, either 1 or 2
                return True
            elif answer == "n":
                print(f"You leave the {found["Name"]} where it was.")
                return False
            else:
                print("Unknown command, please try again")
    while True:
        answer = input(
            f"Both slots are full. Do you want to swap? \n"
            f"1 to swap with Weapon slot 1 {label(inventorySlots["slotWeapon1"])} \n"
            f"2 to swap with Weapon slot 2 {label(inventorySlots["slotWeapon2"])} \n"
            f"3 to leave the {found["Name"]} where it was.\n"
        ).strip()
        if answer == "1" or answer == "2":
            slot = "slotWeapon" + answer  #creates the same string as the dictionary so is easier to locate the key
            old_weapon = inventorySlots[slot]
            if currentWeapon is old_weapon:  #discard item
                currentWeapon = bareKnuckles
                damage = strength + currentWeapon["weaponPower"]
                print("Back to bare knuckles")
            inventorySlots[slot] = dict(found)
            print(f"You dropped the {old_weapon["Name"]} and took the {found["Name"]}.")
            return True
        elif answer == "3":
            print(f"You leave the {found["Name"]} where it was.")
            return False
        else:
            print("Unknown command, please try again")
