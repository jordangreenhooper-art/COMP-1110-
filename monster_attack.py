def monster_attack(attack_power, defender_armour):
  """Calculates the ammount of damage the monster does everytime they attack back by attack_power plus a dice roll from 1 to 4 and finally substracted
  by the defender_armour. It returns the result of that operation"""
  result = (attack_power + dice_roll(1, 4)) - defender_armour
  if result < 0:
      result = 0
      return result
  else:
      return result
