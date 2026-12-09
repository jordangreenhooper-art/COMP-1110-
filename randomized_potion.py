def randomized_potion():
    """Rolls a dice of three to pick a type of potion, then, another dice of 100 pick the probability to get an amount of potions"""
    random_potion = dice_roll(1, 3)
    random_quantity = dice_roll(1, 100)
    potObtained = 0
    slotUsed = ""
    if random_potion == 1:  # for max health potion
        slotUsed = "slotPotion1"
        if random_quantity <= 60:
            potObtained = 2
        elif 61 <= random_quantity <= 75:
            potObtained = 5
        else:
            potObtained = 10
    elif random_potion == 2: #half health potion
        slotUsed = "slotPotion2"
        if random_quantity <= 60:
            potObtained = 4
        elif 61 <= random_quantity <= 75:
            potObtained = 7
        else:
            potObtained = 15
    else:
        slotUsed = "slotPotion3"
        if random_quantity <= 60:
            potObtained = 2
        elif 61 <= random_quantity <= 75:
            potObtained = 5
        else:
            potObtained = 10
    inventorySlots[slotUsed]["Quantity"] = inventorySlots[slotUsed]["Quantity"] + potObtained
    print(f"You obtained {potObtained} {inventorySlots[slotUsed]["Name"]}." +
        f" You currently have {inventorySlots[slotUsed]["Quantity"]} {inventorySlots[slotUsed]["Name"]} ")
