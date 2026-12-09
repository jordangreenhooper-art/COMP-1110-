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
