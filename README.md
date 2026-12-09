# COMP 1110 Final Project: Python's Dungeon

#### Interactive app: file:///C:/Users/jorda/Downloads/python_dungeon_visual_interface.html
#### Team: Fabrizio, Jordan, Rhys — COMP 1110, Fall 2026
#### Repository: https://github.com/jordangreenhooper-art/COMP-1110-

## Description
Python's Dungeon is a early 90's esque dungeon crawler set in a traditional dnd style dungeon. The goal of the game is to pass 10 rooms and defeat Kefka (The final boss) without reaching 0 health. The game will start out prompting any key to start, once a key is entered, the title graphic will appears and ask the user what they would like to do (action_list). The options the player has are selected by numbers 1-4: 1 attack (for combat. If there is no enemy, it prompts a short message and deals no damage.) 2: run (for combat) or move to the next room (outside of combat) 3: check inventory. This prompt allows users to see how many potions they have, what weapons they have/can equip, their hp, xp, and strength, and give the choice to dispose of an item.
	Once the player moves from the title screen, they enter the first room of the dungeon, which prints a short message introducing the game and the dungeon. then giving the user the action list so they can enter the rest of the dungeon. Every room from then on is randomized. Randomization occurs by a random type (empty, combat, or item) of room being rolled. Once a type of room is rolled, the variation of the room (different description/item) is decided by a random roll.
	If a monster is in a room (combat room), the "2" action will function as a "run away" prompt than a "progress" action. The run action rolls a d2 and adds 1 to a counter: if the output is 1, the program will print "Unable to run away" and keep combat running. If the output is 2, then combat will end and the user will enter the next room. If the counter (which is added onto with every 2 action) reaches 3, the run function will only print "Unable to get away!" and keep the user in combat until the enemies or players health reaches 0. After combat ends, the "run away" counter resets to zero. 
	As they player goes through the game, they will encounter item rooms that either contain: a potion (max health, medium health, or medium xp) or a sword (wood, bronze, and Excalibur). Each sword has a unique chance to appear with the wooden sword being the most common and Excalibur being the rarest. all items picked up will be added to the inventory function and can be examined, disposed, and equipped at any point (except after a game over or when the game is beaten) during the game.
	Once the player has gone through 10 randomized rooms, Kefka's room will always be the next room. The final boss room works similar to a combat room, except that enemy health and attack are much greater. Once Kefka's health reaches 0, the game will inform the user of this and prompt them to enter the next room, in which, the game will print a short celebratory message and end the game.
	We chose to do a dungeon crawl for our project as an homage to rpgs we've played and loved.

## The files
dungeon.py — what main() does, and what each of your functions do
functions:
def dice roll(start, side):
This functions acts as a dice roll for certain actions and prompts in the game. It is used as a random number generator that can be added to combat, run away, and room description to give a sense of uncertainty to every action. Making every game a different experience.

def lvl_up():
This function occurs while xp is greater or equal to 10. It acts as a reward for killing enough monsters or obtaining xp potions. Whenever xp is equal or greater than 10, hero_lvl will increase by 1, strength will increase by 2, max_health will increase by 5, and the player's health will be brought back up to their maximum by making health = max_health. To ensure the player doesn;t constantly level up, 10 xp will be reduced from the player's current xp.

def inventory():
This acts as the player's storage space. It can retain up to 2 weapons in two empty dictionaries and hold an endless amount of max health potions, medium health potions, and medium xp potions. The potion slots are fixed with unfixed quantities to give the player more room for potions with less inventory clutter. 

f"What do you want to do?\n"
            f"1 to change assign main weapon.\n"
            f"2 to discard an item. \n"
            f"3 to see your current items and stats. \n"
            f"4 to select a potion. \n"
            f"5 to close inventory\n").strip()

Entering 1 will check each slots status as "Empty" or containing a weapon. If slot 1 and/or 2 are "Empty", the assigned weapon will be returned as "bareKnuckles". If a slot that the user selects contains a weapon, damage will be reassigned to the value of "weaponPower".

Entering 2 will prompt a "discard item" selection. First, all weapon and potions slots and their contents will be shown. When either of the weapon slots are chosen, the function will check if the selected slot is "Empty", if so, the function will print "This slot is currently empty" while still allowing a choice to be made. If the slot contains a weapon, that slot will be changed to empty and currentWeapon will become bareKnuckles. For potion slots, a check will be made to see if the quantity is zero: if so, the function prints "This slot is currently empty". If the slot contains potions, all potions will be discarded from said slot (returned to 0).

Entering 3 will simply show the player's obtained weapons and potions quantities. The player can also see their health compared to max_health, strength, and current xp.

Entering 4 will prompt potion selections. If a slot is selected that contains 0 quantities of potion, the function will print: "No potions left to use..." and remain int he function. When a maximum health potion is available, the function will check if the player's health is equal or greater to max_health; if health is at max, the function prints "Your health is already full.". If the player's health is less than their max_health, their health will brought back to max and the quantity of max health potions will decrease by 1.
The inventory can be prompted to:

Entering 5 simply leaves inventory selection.

def tool_durability():
After each attack, the main weapon's durability gets subtracted by one, when durability reaches 0 it breaks and automatically discards weapon from inventory to bareKnucles

def hero_attack(damage, defender_armour): 
returns the amount of damage the player does every time they choose to attack by adding the damage previously defined with a dice roll between 1 and 6 and subtracting the defenders armour

def monster_attack(attack_power, defender_armour):
Calculates the amount of damage the monster does every time they attack back by attack_power plus a dice roll from 1 to 4 and finally subtracted by the defender_armour. It returns the result of that operation

def label(item):
Shows a weapon as a clean string, instead of a dictionary, it returns the weapon as text

def offer_weapon(found):
Shows a found weapon and lets the player keep it, swap it for one they carry, or leave it. Returns True if the player took it, False if they left it.

def randomized_weapon():
Rolls d100: 60% to wooden, 33% to bronze, 7% to Excalibur

def randomized_potion():
Rolls a dice of three to pick a type of potion, then, another dice of 100 pick the probability to get an amount of potions

 def describe_room(room_number):
 chooses a random preset room every time the user proceeds through the dungeon

 def action_list():
 Allows the player to choose between 4 different actions; attack a monster, run away from a monster, enter the next room, or open their inventory to use a potion or switch weapons. if they input 1 it returns the damage done to the monster and how much the monster did back, if there is no monster it returns 'There are no monsters to be found here...'. 
    if the player inputs 2 and there is a monster it gives them a 50% chance to run away if they get away it returns the next room, if they don't it returns that they were unable to run away and the monster attacks, if there is no monster it returns the next room
    if the player inputs 3 it opens their inventory where they can then choose any of the 5 options in the inventory.

def title():
Shows a title and asks for any key to start playing.

def main():
Runs the game. calls title which asks for the user to press a button to start and then prints the title. describes the first room and then shows the user the action list so they can choose what to do. Then it brings them through the 10 rooms allowing them to choose what to do each time and when they have gone through 10 rooms enters them into the final boss room. Once The final boss is beaten or your health drops below 0 the game ends.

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

describe_room():
We decided to make the room types randomized so that each run can be different. This makes the game less monotonous and retain some replay value. 
	To keep said rooms interesting, we gave them all two unique room descriptions.

randomize_item():
We chose to make items random to give the game some uncertainty and give players advantages against enemies.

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
1. Download VS Code at https://code.visualstudio.com/
2. Place both the dungeon.py code and test_dungeon.py into a new folder
3. Download the "Python" Extension at https://marketplace.visualstudio.com/items?itemName=ms-python.python
4. open terminal
5. type pip install pytest in terminal
6. if this doesn;t work, type python -m pip install pytest
7. Click the bubbling flask icon on the left side
8. select "configure pytest"
9. select Python
10. select .root()
11. open terminal (in VS Code)
13. open test_dungeon.py
14. press the play button
15. and tests will run!

## Known limitations
- Monster damage is can only be 9 dmg max (randomize roll max)
- Final Boss damage maxes out at 13
- Monster Health is always the same
- You can only hold two swords
- There are no other options in combat other than run away, open inventory, and attack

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
All group members helped with every function but the member who did the most of the function takes ownership
Name - Function
Fabrizio:
	inventory
	monster_attack
	tool_durability
	label
	offer_weapon
	randomized_weapon
	health_potion(updated & final version)
Jordan: 
	dice_roll
	hero_attack
	action_list
	main
Rhys:
	level_up
    health_potion(original version)
	describe_room
	
	
## Group Contributions
describe_room
health potion




