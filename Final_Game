import random 
def dice_roll(start, sides): 
    """returns a random integer between the chosen sarting and ending integers"""
    return random.randint(start, sides)
xp = 1
hero_lvl = 1 
strength = 5
max_health = 10
health = 10
xp_up = 10
monster = False
monster_health = 10
monster_damage = 5
final_monster = False
final_monster_health = 50
final_monster_damage = 5 + dice_roll(1, 4)
halfPotion = max_health // 2
halfXp = xp_up // 2
count = 0
# weapon options
empty = {"Name": "Empty"}
bareKnuckles = {"Name": "Bare Knuckles", "weaponPower": 3, "weaponDurability": 999}
woodWeapon = {"Name": "Wooden Sword", "weaponPower": 5, "weaponDurability": 3}
bronzeWeapon = {"Name": "Bronze Sword", "weaponPower": 7, "weaponDurability": 5}
excalibur = {"Name": "Excalibur Sword", "weaponPower": 15, "weaponDurability": 100}
# potion options
maxHealthPotion = {"Name": "Maximum health potion", "Health restored": max_health, "Quantity": 0}
halfHealthPotion = {"Name": "Medium health potion", "Health restored": halfPotion, "Quantity": 0}
halfXpPotion = {"Name": "Medium experience potion", "Experience gained": halfXp, "Quantity": 0}

inventorySlots = {"slotWeapon1": dict(empty),
                  "slotWeapon2": dict(empty),
                  "slotPotion1": dict(maxHealthPotion),
                  "slotPotion2": dict(halfHealthPotion),
                  "slotPotion3": dict(halfXpPotion)
                  }
def lvl_up():
  """When xp variable equals or becomes greater than 10, hero_lvl increases by 1, strength increases by 2, max_health increases by 5, health is brought to the new max_health, and the xp_to_lvl states how much xp is required to level up."""
  global xp, hero_lvl, strength, max_health, health, xp_to_lvl, damage, halfPotion, halfXp
  while xp >= 10:
      xp = xp - 10
      hero_lvl = hero_lvl + 1
      strength = strength + 2
      max_health = max_health + 5
      health = max_health
      xp_to_lvl = 10 - xp
      halfPotion = max_health // 2 
      halfXp = xp_up // 2
      inventorySlots["slotPotion1"]["Health restored"] = max_health
      inventorySlots["slotPotion2"]["Health restored"] = halfPotion
      inventorySlots["slotPotion3"]["Experience gained"] = halfXp
  
      damage = strength + currentWeapon["weaponPower"]
      
      print(f"You leveled up! \nYour strength is now at {strength} \nyour maximum health is now {max_health}. \nTo get to the next level, you need {xp_to_lvl} xp")
    
# default weapon
currentWeapon = bareKnuckles

damage = strength + currentWeapon["weaponPower"]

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


def hero_attack(damage, defender_armour): 
    """"returns the ammount of damage the player does everytime they choose to attack by adding the damage previously defined with a dice roll between 1 and 6 and subtracting the defenders armour"""
    roll = dice_roll(1, 6)
    if damage + roll >= defender_armour:
        return damage + roll - defender_armour
    else:
        return 0
def monster_attack(attack_power, defender_armour):
  """Calculates the ammount of damage the monster does everytime they attack back by attack_power plus a dice roll from 1 to 4 and finally substracted
  by the defender_armour. It returns the result of that operation"""
  result = (attack_power + dice_roll(1, 4)) - defender_armour
  if result < 0:
      result = 0
      return result
  else:
      return result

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
def randomized_weapon():
  """Rolls d100: 60% to wooden, 33% to bronze, 7% to excalibur"""
  foundSword = 0
  random_weapon = dice_roll(1, 100)
  if random_weapon <= 60:
    foundSword = woodWeapon
  elif 60 < random_weapon < 94:
    foundSword = bronzeWeapon
  else:
      foundSword = excalibur
  return foundSword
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


def describe_room(room_number):
  """chooses a random preset room everytime the user proceeds through the dungeon"""
  global monster, final_monster, final_monster_health, monster_health
  variRoom1 = dice_roll(1, 2)
  variRoom = dice_roll(1, 3) #decides which room variation will be produced. There are 3 for each room type
  if room_number == 1: #very first room 
    monster = False
    if variRoom1 == 1:
        print("You have entered to a dark, wet, and empty dungeon. You see a human carcass chained to a brick wall. \nThe door you came from has now disapeared. You hear a whisper: To escape you must survive all rooms within Python's dungeouns \nWe wish you worst of lucks...")
        return monster 
    elif variRoom1 == 2:
        print(f"Darkness surrounds you as you step into a cold dungeon.\nThe strench of decay fills the air. A human carcass hangs lifesssly from chains bolted int othe brick wall.\nYou instinctively turn back, but the entrance is gone. There is no way out. \nA faint whisper creeps into your ears:\n\"There is only one way to escape. Survive every room in the dungeons of python") 
        return monster 
  elif room_number == 2: #monster rooms
     monster = True
     if variRoom == 1:
       monster_health = 10
       print ("As you step foot into the room, a monster jumps at you!")
       return monster, monster_health
     elif variRoom == 2:
       monster_health = 10
       print(f"The creak of the tarnished door alerts a monster to your presence!")
       return monster, monster_health 
     else:
       monster_health = 10
       print("A terrifying beast suddenly lunges at you!")
       return monster, monster_health 
     #initiate combat
  elif room_number == 3: #empty room
    monster = False
    if variRoom == 1:
      print("You enter the room and see nothing but blood covering the floor and walls.\nThe room is otherwise empty.\nTake this as an opportunity to heal before heading to the next room. ")
      return monster
    elif variRoom ==2:
      print("The door creaks as you open it, as you peak past the door you are greated with a overwhelming smell.\nThe room is empty but you may not want to stay long.")
      return monster 
    else:
      print("A silent darkness envelops you. You're alone, for now...")
  elif room_number == 4: #item 
        monster = False
        if variRoom == 1:
          print("As you enter the room a shine catches your attention. You found an item aside a skeleton.")

          offer_weapon(randomized_weapon())
         
        elif variRoom == 2:
           print("A faint glimmer catches your attention. You spot a small chest hidden in a dark corner")
           randomized_potion()
          
        else:
          print("Among the darkness, you notice a glimmer beside a long-forgotten cadaver. An item awaits.")
          randomItem = dice_roll(1, 2)
          if randomItem == 1:
              offer_weapon(randomized_weapon())
          else:
              randomized_potion()
          
  elif room_number == 5: #final boss room
    final_monster = True 
     
    print("The glistening doors groan as they open. Heaves of treasure speckle against the torches lining the walls. At the end of the throne room, a hoarse cackle eminates from a cloaked figure. \nKefka: Many have stood where you stand, and you shall fall as they have!")
    
def action_list():
    """Allows the player to choose between 4 different actions; attack a monster, run away from a monster, enter the next room, or open their inventory to use a potion or switch weapons. if they input 1 it returns the damage done to the monster and how much the monster did back, if there is no monster it returns 'There are no monsters to be found here...'. 
    if the player inputs 2 and there is a monster it gives them a 50% chance to run away if they get away it returns the next room, if they dont it reutrns that they were unable to run away and the monster attacks, if there is no monster it returns the next room
    if the player inputs 3 it opens their inventory where they can then choose any of the 5 options in the inventory."""
    global xp, count, monster, monster_health, monster_damage, final_monster, final_monster_health, health, hero_lvl, strength, max_health, xp_to_lvl, xp_up, damage
    
    while True:
        user_input = input(
            f"Input an option for which action you would like to execute?:\n"
            f"1 for attack.\n"
            f"2 for run or enter next room.\n"
            f"3 for open inventory\n"
        )

        if user_input == '1' and monster == True:
            if health > 0:
                damage_done = hero_attack(damage, 5)
                tool_durability()
                print(f"You swing to deal {damage_done} damage!")
                monster_health = monster_health - damage_done

                if monster_health > 0:
                    print(f'The enemies health is now: {monster_health}')
                    print("Now it's the enemy's turn")

                    monster_damage = monster_attack(5, 0)
                    health = health - monster_damage

                    if health <= 0:
                        print(f"The monster attacked you for {monster_damage} damage, your health is now: 0")
                        print("You have died. Game over")
                        break
                    else:
                        print(f"The monster attacked you for {monster_damage} damage, your health is now: {health}")

                elif monster_health <= 0:
                    print(f'The enemies health is now: 0')
                    xp = xp + 5
                    print("You have defeated the monster. You gain 5 XP.")
                    lvl_up()
                    monster = False

                else:
                    print("You have died. Game Over")
                    break

        elif user_input == "1" and final_monster == True:
                if health > 0:
                    damage_done = hero_attack(damage, 5)
                    tool_durability()
                    final_monster_health = final_monster_health - damage_done
                    print(f"You deal {damage_done} to Kefka.")

                    if final_monster_health > 0:
                        print(f'The enemies health is now: {final_monster_health}')
                        print("Now it's the enemy's turn")

                        monster_damage = monster_attack(final_monster_damage, 0)
                        health = health - monster_damage

                        if health <= 0:
                            print(f"Kefka attacked you for {monster_damage} damage, your health is now: 0")
                            print("You Have Died, Game over")
                            break
                        else:
                            print(f"Kefka attacked you for {monster_damage} damage, your health is now: {health}")

                    elif final_monster_health <= 0:
                        print(f'Kefkas health is now: 0')
                        print("You defeated Kefka! His reign of evil has been stopped, peace has returned to the land, and his riches are yours!")
                        final_monster = False
                        break

                 

                else:
                    print("You have died, Game over")
                    break

        elif user_input == "1" and monster == False and final_monster == False:
            print("There are no monsters to be found here...")
            continue

        elif user_input == "2" and monster == True and final_monster == False:
            if health > 0:
                if count >= 3:
                        monster_damage = monster_attack(5, 0)
                        health = health - monster_damage

                        if health <= 0:
                            print("There's no way out! You have to fight")
                            print(f"The monster attacked you for {monster_damage} damage, your health is now: 0")
                            print("You have died. Game over")
                            break
                        else:
                            print("There's no way out! You have to fight")
                            print(f"The monster attacked you for {monster_damage} damage, your health is now: {health}")

                else:
                    roll = dice_roll(1, 2)

                    if roll == 2:
                        print("Got away safely")
                        count = 0
                        monster = False
                        break

                    elif roll == 1:
                        print("Unable to run away")
                        count = count + 1

                        monster_damage = monster_attack(5, 0)
                        health = health - monster_damage

                        if health <= 0:
                            print(f"The monster attacked you, your health is now: 0")
                            print("You have died, Game over")
                            break
                        else:
                            print(f"The monster attacked you, your health is now: {health}")
                            continue

            else:
                print("You have died, game over")
                break

        elif user_input == "2" and final_monster == True:
           monster_damage = monster_attack(final_monster_damage, 0)
           health = health - monster_damage
           if health <= 0:
              print("There's no way out! You have to fight")
              print(f"Kefka attacked you for {monster_damage} damage, your health is now: 0")
              print("You have died, game over")
              break
           else:
              print("There's no way out! You have to fight")
              print(f"Kefka attacked you for {monster_damage} damage, your health is now: {health}")

        elif user_input == "2" and not monster and not final_monster:
            if health > 0:
                count = 0
                print("Entering Next room")
                break
            else:
                print("You have died, game over")
                break

        elif user_input == '3':
            inventory()

        else:
          print("Invalid Input. Try again")
            

def title():
  """Shows a title and asks for any key to start playing."""
  user_input = input("press any key to start")
  print(r"""                   
                  .----..-.  .-..---. .-. .-. .----. .-. .-. .----.   
                  | {}  }\ \/ /{_   _}| {_} |/  {}  \|  `| |{ {__     
                  | .--'  }  {   | |  | { } |\      /| |\  |.-._} }   
                  `-'     `--'   `-'  `-' `-' `----' `-' `-'`----'    
                  .----. .-. .-..-. .-. .---. .----..----. .-. .-.    
                  | {}  \| { } ||  `| |/   __}| {_ /  {}  \|  `| |    
                  |     /| {_} || |\  |\  {_ }| {__\      /| |\  |    
                  `----' `-----'`-' `-' `---' `----'`----' `-' `-'    
    
                                     __________
                                    /\____;;___\
                                   | /         /
                                   `. ())oo() .
                                    |\(%()*^^()^\
                                   %| |-%-------|
                                  % \ | %  ))   |
                                  %  \|%________|
                            ejm97  %%%%
                          
    """)

def main():
    """Runs the game. calls title which asks for the user to press a button to start and then prints the title. describes the first room and then shows the user the action list so they can choose what to do.
    Then it brings them through the 10 rooms alllowing them to choose what to do each time and when they have gone through 10 rooms enters them into the final boss room"""
    global monster_health
    title()
    describe_room(1)
    action_list()
    if health <= 0:
        return

    for i in range(10):
        monster_health = 10
        describe_room(dice_roll(2, 4))
        if health <= 0:
            return
        action_list()
        if health <= 0:
            return

    describe_room(5)
    while final_monster_health > 0 and health > 0:
        action_list()


if __name__ == "__main__":
    main()
