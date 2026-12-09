def hero_attack(damage, defender_armour): 
    """"returns the ammount of damage the player does everytime they choose to attack by adding the damage previously defined with a dice roll between 1 and 6 and subtracting the defenders armour"""
    roll = dice_roll(1, 6)
    if damage + roll >= defender_armour:
        return damage + roll - defender_armour
    else:
        return 0
