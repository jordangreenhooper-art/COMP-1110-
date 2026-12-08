def tool_durability():
    """After each attack, the main weapon's durability gets substracted by one, when durability reaches 0 it breaks and automatically discards 
    weapon from inventory to bareKnucles"""
    global currentWeapon, damage

    if currentWeapon is bareKnuckles:
        return
    currentWeapon["weaponDurability"] -= 1

    if currentWeapon["weaponDurability"] <= 0:
        for slot in ("slotWeapon1", "slotWeapon2"):
            if inventorySlots[slot] is currentWeapon:
                inventorySlots[slot] = dict(empty)
                break
        currentWeapon = bareKnuckles
        damage = strength + currentWeapon["weaponPower"]
        print ("Your weapon just broke! Now it's you and your bare hands.")

