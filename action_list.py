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
