def label(item):
    """Shows a weapon as a clean string, instead of a dictionary, it returns
    the weapon as text"""
    if "Quantity" in item:  #if item is a potion
        if "Experience gained" in item:  #Experience potion
            text = f"{item["Name"]}. Gives {item["Experience gained"]} XP. Quantity {item["Quantity"]}"
        else:
            text = f"{item["Name"]}. Restores {item["Health restored"]}. Quantity {item["Quantity"]}"
    else:
        text = f"{item["Name"]}. Power {item["weaponPower"]}, Durability {item["weaponDurability"]}"
        if item is currentWeapon:
            text += " [equipped]"
    return text
