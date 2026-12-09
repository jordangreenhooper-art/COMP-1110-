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
