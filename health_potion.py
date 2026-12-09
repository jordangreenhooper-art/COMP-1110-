
"""Original Health/Med Health/Xp potion design. Used back when the inventory system held one potion per potion slot"""
def max_health_potion(hero_health, hero_max_health):
    if hero_health == hero_max_health:
        print("Your health is already full!")
    elif inventorySlots["slotPotion1"]["Name"] == "Maximum health potion":
      hero_health = hero_max_health
      inventorySlots["slotPotion1"]["Name"] = "Empty"
      print(f"Your health is brought to {hero_health} HP")
    elif inventorySlots["slotPotion2"]["Name"] == "Maximum health potion":
      hero_health = hero_max_health
      inventorySlots["slotPotion2"]["Name"] = "Empty"
      print(f"Your health is brought to {hero_health} HP")
    elif inventorySlots["slotPotion3"]["Name"] == "Maximum health potion":
      hero_health = hero_max_health
      inventorySlots["slotPotion3"]["Name"] == "Empty"
      print(f"Your health is brought to {hero_health} HP")
    else:
      print("You have no Maximum health potions in your inventory!")
    return hero_health

def half_health_potion(hero_health, hero_max_health)
  if hero_health == hero_max_health:
          print("Your health is already full!")
      elif inventorySlots["slotPotion1"]["Name"] == "Half health potion":
        hero_health = (hero_health / 2) + hero_health
        inventorySlots["slotPotion1"]["Name"] = "Empty":
          print(f"Your health is brought to {hero_health} HP")
      elif inventorySlots["slotPotion2"]["Name"] == "Half health potion":
        hero_health = (hero_health / 2) + hero_health
        inventorySlots["slotPotion2"]["Name"] = "Empty":
          print(f"Your health is brought to {hero_health} HP")
      elif inventorySlots["slotPotion3"]["Name"] == "Half health potion":
        hero_health = (hero_health / 2) + hero_health
        inventorySlots["slotPotion3"]["Name"] = "Empty":
          print(f"Your health is brought to {hero_health} HP")
      else:
        print("You have no Half health potion in your inventory!")
      return hero_health

def xp_potion(xp)
      if inventorySlots["slotPotion1"]["Name"] == "Xp potion":
        xp = xp + 10
          print(f"Your XP is brought to {xp} HP")
      elif inventorySlots["slotPotion2"]["Name"] == "Xp potion":
        xp = xp + 10
          print(f"Your health is brought to {hero_health} HP")
      elif inventorySlots["slotPotion3"]["Name"] == "Xp potion":
        xp = xp + 10
          print(f"Your health is brought to {hero_health} HP")
      else:
        print("You have no Xp potions in your inventory")
