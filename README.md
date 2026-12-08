# Project title

#### Interactive app: <Google AI Studio app URL>
#### Team: Fabrizio, Jordan, Rhys — COMP 1110, Fall 2026
#### Repository: https://github.com/jordangreenhooper-art/COMP-1110-

## Description
Python's Dungeon is a early 90's esque dungeon crawler set in a traiditonal dnd style dungeon. The goal of the game is to pass 10 rooms and defeat Kefka without reaching 0 health. The game will start out prompting any key to start, once a key is entered, the title graphic will appears and ask the user what they would like to do (action_list). The options the player has are selected by numbers 1-4: 1 attack (for combat. If there is no enemy, it prompts a short message and deals no damage.) 2: run (for combat) or move to the next room (outside of comabt) 3: check inventory. This prompt allows users to see how many potions they have, what weapons they have/can equip, their hp, xp, and strength, and give the choice to dispose of an item.
	Once the player moves from the title screen, every room from then on is randomized. Randomization occurs by a random type (empty, combat, or item) of room being rolled. Once a type of room is rolled, the variation of the room (different description/item) is decided by a random roll.
	If a monster is in a room (combat room), the "2" action will function as a "run away" prompt than a "progress" action. The run action rolls a d2 and adds 1 to a counter: if the output is x, the program will print "Unable to run away" and keep combat running. If the output is x, then combat will end and the user will enter the next room. If the counter (which is added onto with every 2 action) reaches 3, the run function will only print "Unable to get away!" and keep the user in combat until the enemey's health reaches 0. As they player goes through the game, they will encounter item rooms that either contain: a potion (max health, medium health, or medium xp) or a sword (wood, bronze, and excalibur) all items picked up will be added to the inventory function and can be examined, disposed, and equipped at any point (except after a game over or when the game is beaten) during the game.
	Once the player has gone through 10 randomized rooms, Kefka's room will always be the next room. The final boss room works similar to a combat room, except that enemey health and attack are much greater. Once Kefka's health reaches 0, the game will inform the user of this and prompt them to enter the next room, in which, the game will print a short celebratory message and end the game. 

## The files
dungeon.py — what main() does, and what each of your functions is for.
test_dungeon.py — what each test checks.

## Design decisions
Combat:
Combat is set with two functions:
hero_attack and monster_attack
hero_attack occurs when the user types "2" into action_list input. It calculates the strength, attack power, and random roll and adds them together to deduce from monster_health. After this calculations, the program will check if the monster_hp is zero. If this check doesn't pass, monster_attack will calculate a random roll into 5 and deduce the result from hero_health.
If hero_health reaches zero (at any point) the game loop will break and the player will be forced to restart the game.

Inventory:
The inventory system utilizes a dictionary system to store item names. These item names have their own dictionary items of Name, weaponPower, and weaponDurability that are called back whenever the name associated with the slot changes.
	For potions, this remains relatively the same except instead of adding one potion per potion slot, each potion slot has an associated potion type that is added onto whenever potions are obtained.
	whenever a sword is offered (via offer_weapon(found):) and the user accepts it, the Name of slot 1 or slot 2 will go from empty to whichever weapon is found.

Action List:

Room Generation:

Final Boss Design:


## How to run it
pip install -r requirements.txt
python3 project.py
How to run main game code/play Python's Dungeon
1. Download game_code.py
2. create folder (it can be named anything)
3. Place game_code.py into folder
4. Go to folder title and enter "cmd"
5. cmd prompt will appear with the folder directory typed out. next to the folder directory, type "dir" to open the folder within the terminal.
6. simply type the file (game_code.py) desired and the game will start! If you have an IDE (such as VS Code, it may auto-launch)

If the user has an IDE:
1:Download game_code.py
2:Open files and double click game_code.py
3:Your IDE will auto-launch and place the game within a new file
4:Run the game by clicking the play/run button in the top right corner of the IDE


## How to run the tests:
pytest test_project.py



## Known limitations
- Monster damage is can only be 5 dmg max (randomize roll max)
- 
## Individual contributions
Name — which functions they wrote.

## Sources
Pytest Setup and asserts:
https://www.youtube.com/watch?v=EgpLj86ZHFQ
https://www.youtube.com/watch?v=mzlH8lp4ISA
https://docs.pytest.org/en/stable/how-to/monkeypatch.html

Running a python file in terminal/cmd prompt:
https://www.youtube.com/watch?v=s8bp1OavluQ

ASCII Art of Chest in title:
https://www.asciiart.eu/art/a08d313773d5a75e
(Art by ejm97 (watermark below art))

ASCII Art Text in Title:
https://patorjk.com/software/taag/#p=display&f=JS+Bracket+Letters&t=Pythons+Dungeon&x=none&v=4&h=4&w=80&we=false
(JS Bracket Letters)




## Individual contributions
Name - Function




