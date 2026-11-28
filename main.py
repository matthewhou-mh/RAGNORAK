import os
from getkey import getkey, keys

print(
    "Please wait while we install the modules (this will take a few seconds)")
from replit import db
from os import system as clears
from time import sleep as slp
from random import randint as getChance
from math import floor, ceil, inf
from termcolor import colored
from collections import deque
import sys

sys.setrecursionlimit(10**7)
dev = db["Developer"]
db["Developer"] = dev
print(db["Matthew"])
def clear():
	try:
		clears("clear")
	except:
		clears("cls")


clear()
testingPhase = False
if testingPhase:
	oldSlp = slp

	def slp(sec):
		oldSlp(0)


def findindex(name, stufftobuy):
	idx = 0
	for i in stufftobuy:
		if i["name"] == name:
			return idx
		idx += 1
	return -1


#	itemsinShop = [{"name": "Sword of Strength", "type": "alwaysActive", "usability": None}, {"name": "Spell of Asclepius (Level 1)", "type": "usable", "usability": "1"}, {"name": "Spell of Asclepius (Level 2)", "type": "usable", "usability": "1"}, {"name": "Teeth of Poison", "description": "Originally found by (dead) adventerurs in the Dungeons, but lost in their dead, cold, hands, only to be found by many adventerurs that then died again, the Teeth of Poison is notorious for its ability to poison another. It was made by Akhlys, the God of Poison. It decreases the enemy's health by floor(1%) every hit.", "cost": "75", "type": "alwaysActive", "usability": None}, {"name": "Sword of Resilience (Level 3)", "description": "the Sword of Resilience was discovered in the mythical temple called ναός της δύναμης (Temple of Strength) in the Old Language. Nothing is known of the origins of the sword or the temple. The sword gives the user a 50% damage boost when the user falls below 50% health", "cost": "80", "type": "alwaysActive", "usability": None}, {"name": "Club of the Old Giants", "description": "Behold, the Old Giants, the once peaceful beasts roaming the land, turned evil, wrecking havoc everywhere. This club was found by brave adventerurs that went in the Dungeons (and never resurfaced). Crafted by Haphaestus. Gives the user a 10% chance of dealing ceil(250%) more damage.", "cost": "130", "type": "alwaysActive", "usability": None}, {"name": "Shadow Travel", "description": "The Hellhounds travel without notice, and prey and kill all those who are near them. Their prey are dead before they catch sight of them. Shadow Travelling allows the user a 20% chance of dogding an attack, and a 5% chance to heal 10% of (maxhealth - health)", "cost": "175", "type": "alwaysActive", "usability": None}, {"name": "Hydra Heal", "description": "The Legendary Hydra, one of the evil members of the Circle have this powerful weapon at hand. Hydras as notorious for being near inkillable, as if you kill its head, two more spawn in its place. Nearly everyone who faces this cruel creature has died in its grips. It grants the user a 25% chance of healing 15% (maxhealth - health), 3% chance to make an attack ineffective, and a 5% chance to do 600% damage.", "cost": "300", "type": "alwaysActive", "usability": None}, {"name": "Blade of Weakness", "description": "The Terrorizer, the Guardian of the First Gate and the first Member of the Circle, beholds the one and only weapon in the First Dungeon. This weapon decreases damage of victim by 2% for that round on each hit.", "cost": "90", "type": "alwaysActive", "usability": None}, {"name": "Blood Drinker", "description": "has a 20% chance to drain randint(1-5%) of victim's health, and add it to themselves", "cost": "150", "type": "usable", "usability": "1"}, {"name": "Warforged Sword", "description": "has a 10% chance of ignoreing 50% of opponent's shieldPercentage.", "cost": "30", "type": "alwaysActive", "usability": None}, {"name": "Wizard's Staff", "description": "has a 5% chance to deal 1000% as much damage, and a 10% chance to confuse the opponent-- do wizarddamage + db[name]damage to the db[name]", "cost": "250", "type": "alwaysActive", "usability": None}, {"name": "Golem Smash", "description": "has opponentshieldPercentage percent chance to deal opponenthealth percent damage", "cost": "500", "type": "alwaysActive", "usability": None}]
def doDamage(doDamage,
             takeDamage,
             name,
             character,
             doDamageItems=None,
             takeDamageItems=None):
	itemshad = db[name]["stats"]["items"]
	db[name]["stats"]["attackDmg"] = str(floor(float(db[name]["stats"]["attackDmg"])))
	if db[name] == doDamage:
		otheritemshad = takeDamage["stats"]["items"]
	else:
		otheritemshad = doDamage["stats"]["items"]
	if ("Warforged Sword" in itemshad and getChance(1, 10) == 1
	    and doDamage == db[name]) or ("Warforged Sword" in otheritemshad
	                                  and getChance(1, 10) == 1
	                                  and takeDamage == db[name]):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) / 100) // 200))
	else:
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        floor(
		            int(doDamage["stats"]["attackDmg"]) *
		            (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100))))
	if ("Sword of Strength" in itemshad
	    and doDamage == db[name]) or ("Sword of Strength" in otheritemshad
	                                  and takeDamage == db[name]):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100) // 5))
		if getChance(1, 100) <= 3 and int(doDamage["stats"]["attackDmg"]) >= int(
		    db[name]["stats"]["health"]) // 10:
			db[name]["stats"]["health"] = str(
			    int(db[name]["stats"]["health"]) +
			    int(doDamage["stats"]["attackDmg"]))
	if ("Teeth of Poison" in itemshad
	    and doDamage == db[name]) or ("Teeth of Poison" in otheritemshad
	                                  and takeDamage == db[name]):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) -
		    int(takeDamage["stats"]["health"]) // 100)
	if ("Sword of Resilience (Level 3)" in itemshad and doDamage == db[name] and
	    int(db[name]["stats"]["health"]) < int(db[name]["stats"]["maxhealth"]) //
	    2) or ("Sword of Resilience (Level 3)" in otheritemshad
	           and takeDamage == db[name] and int(doDamage["stats"]["health"]) <
	           int(doDamage["stats"]["maxhealth"]) // 2):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100)) // 2)
	if ("Club of the Old Giants" in itemshad
	    and doDamage == db[name]) or ("Club of the Old Giants" in otheritemshad
	                                  and takeDamage == db[name]):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100) // 5))
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) - floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100) * 2 //
		        1))
	if ("Shadow Travel" in itemshad
	    and doDamage != db[name]) or ("Shadow Travel" in otheritemshad
	                                  and takeDamage != db[name]):
		if getChance(1, 5) == 1:
			takeDamage["stats"]["health"] = str(
			    int(takeDamage["stats"]["health"]) + floor(
			        int(doDamage["stats"]["attackDmg"]) *
			        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100)))
		if getChance(1, 20) == 1:
			db[name]["stats"]["health"] = (int(db[name]["stats"]["maxhealth"]) -
			                               int(db[name]["stats"]["health"])) // 10
	if ("Blade of Weakness" in itemshad
	    and doDamage != db[name]) or ("Blade of Weakness" in otheritemshad
	                                  and takeDamage != db[name]):
		takeDamage["stats"]["health"] = str(
		    int(takeDamage["stats"]["health"]) + floor(
		        int(doDamage["stats"]["attackDmg"]) *
		        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100)) // 50)
	if ("Golem Smash" in itemshad
	    and doDamage == db[name]) or ("Golem Smash" in otheritemshad
	                                  and takeDamage == db[name]):
		if getChance(1, 100) <= int(takeDamage["stats"]["shieldPercentage"]):
			takeDamage["stats"]["health"] = str(
			    int(takeDamage["stats"]["health"]) -
			    int(takeDamage["stats"]["shieldPercentage"]))
	if ("Wizard Staff" in itemshad
	    and doDamage == db[name]) or ("Wizard Staff" in otheritemshad
	                                  and takeDamage == db[name]):
		if getChance(1, 20) == 1:
			takeDamage["stats"]["health"] = str(
			    int(takeDamage["stats"]["health"]) - floor(
			        int(doDamage["stats"]["attackDmg"]) *
			        (1 - int(takeDamage["stats"]["shieldPercentage"]) // 100)) * 10)
		if getChance(1, 10) == 1:
			db[name]["stats"]["health"] = int(
			    db[name]["stats"]["health"]) - 20 + int(db[name]["stats"]["damage"])
	if "Blood Drinker" in itemshad or "Blood Drinker" in otheritemshad:
		if getChance(1, 5) == 1:
			drained = (100 - getChance(1, 5)) / 100
			takeDamage["stats"]["health"] = str(
			    int(int(takeDamage["stats"]["health"]) * drained))
			doDamage["stats"]["health"] = str(
			    int(doDamage["stats"]["health"]) +
			    int(int(takeDamage["stats"]["health"]) * drained))
	if int(db[name]["stats"]["health"]) < 0:
		db[name]["stats"]["health"] = db[name]["stats"]["maxhealth"]
		write("You have died.")
		runMenu("mainMenu")
	if int(doDamage["stats"]["health"]) > int(doDamage["stats"]["maxhealth"]):
		doDamage["stats"]["health"] = doDamage["stats"]["maxhealth"]
	if int(takeDamage["stats"]["health"]) > int(
	    takeDamage["stats"]["maxhealth"]):
		takeDamage["stats"]["health"] = takeDamage["stats"]["maxhealth"]

startspeed = 0.05
#the space speed is speed * 3/10
def writestart(sentence, addnewline=True):
	sentence = sentence.split(" ")
	list = []
	for i in range(len(sentence)):
		list.append(sentence[i] + " ")
	for i in range(len(list)):
		for j in range(len(list[i])):
			if list[i][j] == " ":
				slp(startspeed * 3 / 10)
			else:
				slp(startspeed)
			print(list[i][j], end="", flush=True)
	if addnewline:
		print("")


def writeinColorstart(sentence,
                      color=None,
                      on_color=None,
                      attr=None,
                      addnewline=True):
	#reference:	colored('text', 'color')
	sentence = sentence.split(" ")
	list = []
	for i in range(len(sentence)):
		list.append(sentence[i] + " ")
	for i in range(len(list)):
		for j in range(len(list[i])):
			if list[i][j] == " ":
				slp(startspeed * 3 / 10)
			else:
				slp(startspeed)
			if not color:
				print(list[i][j], end="", flush=True)
			else:
				print(colored(list[i][j], color, on_color, attrs=attr),
				      end="",
				      flush=True)
	if addnewline:
		print("")


speed = 7


def write(sentence, addnewline=True):
	sentence = sentence.split(" ")
	list = []
	for i in range(len(sentence)):
		list.append(sentence[i] + " ")
	for i in range(len(list)):
		for j in range(len(list[i])):
			if list[i][j] == " ":
				slp((float(speed)) / 90)
			else:
				slp((float(speed)) / 40)
			print(list[i][j], end="", flush=True)
	if addnewline:
		print("")


def writeinColor(sentence,
                 color=None,
                 on_color=None,
                 attr=None,
                 addnewline=True):
	#reference:	colored('text', 'color')
	sentence = sentence.split(" ")
	list = []
	for i in range(len(sentence)):
		list.append(sentence[i] + " ")
	for i in range(len(list)):
		for j in range(len(list[i])):
			if list[i][j] == " ":
				slp((float(speed)) / 90)
			else:
				slp((float(speed)) / 40)
			if not color:
				print(list[i][j], end="", flush=True)
			else:
				print(colored(list[i][j], color, on_color, attrs=attr),
				      end="",
				      flush=True)
	if addnewline:
		print("")


test = False
if test:

	def write(sentence, addnewline=True):
		sentence = sentence.split(" ")
		list = []
		for i in range(len(sentence)):
			list.append(sentence[i] + " ")
		for i in range(len(list)):
			for j in range(len(list[i])):
				print(list[i][j], end="", flush=True)
		if addnewline:
			print("")

	def writeinColor(sentence,
	                 color=None,
	                 on_color=None,
	                 attr=None,
	                 addnewline=True):
		#reference:	colored('text', 'color')
		sentence = sentence.split(" ")
		list = []
		for i in range(len(sentence)):
			list.append(sentence[i] + " ")
		for i in range(len(list)):
			for j in range(len(list[i])):
				if not color:
					print(list[i][j], end="", flush=True)
				else:
					print(colored(list[i][j], color, on_color, attrs=attr),
					      end="",
					      flush=True)
		if addnewline:
			print("")


Old_Input = input


def inputt(x, start=False):
	if start:
		writestart(x)
	else:
		write(x)
	return input(">> ")


def isinDB(x):
	if x in db.keys():
		return True
	else:
		return False


def ban(name, nameban):
	if name == "Developer":
		db[nameban]["banned"] = True


#		del db[nameban]
for i in db.keys():
	if not db[i]["password"]:
		del db[i]


def runMenu(where):
	global speed
	clear()
	if (where == "mainMenu"):
		write("Hello", addnewline=False)
		writeinColor(name, color="blue", attr=['bold', 'dark'], addnewline=False)
		write("! Nice to see you! What do you want to do?")
		writeinColor("> Train", color="red", attr=['dark'])
		writeinColor("> CheckStats", color="green")
		writeinColor("> Shop", color="yellow")
		writeinColor("> Dungeons", color="blue")
		writeinColor("> Ally", color="magenta")
		writeinColor("> Fight [Not added yet Fight a member]", color="cyan")
		writeinColor("> Search", color="blue", attr=['dark'])
		writeinColor("> Leaderboard", color="yellow", attr=['dark'])
		writeinColor("> Horse [Incomplete]", color="green")
		writeinColor("> Speed [Switch text printing speed]",
		             color="magenta",
		             attr=["bold", "dark"])
		writeinColor('> Leave', color="red", attr=['bold'])
		if name == "Developer":
			print("\n")
			writeinColor("> Kick",
			             color="red",
			             attr=['bold', 'dark', 'underline', 'blink'])
		toDo = input("").lower()
		toNextWhere = "mainMenu"
		if toDo == "speed":
			write(
			    "Input a number from 1 to 11, 1 being the slowest, 11 being instant."
			)
			speed = 11 - int(input(">	"))
			db[name]["speed"] = str(speed)
			toNextWhere = "mainMenu"
		if toDo == "kick" and name == "Developer":
			writeinColor("Who do you want to kick?", color="white", attr=['bold'])
			tobeKick = input(">> ")
			listofName = []
			for i in db.keys():
				listofName.append(i)
			if not tobeKick == "Developer" and tobeKick in listofName:
				ban(name, tobeKick)
		if toDo == "fight":
			writeinColor("Who do you want to fight?", color="blue", attr=['dark'])
			whofight = inputt("")
			if whofight in db.keys():
				while int(db[whofight]["stats"]["health"]) > 0 and int(
				    db[name]["stats"]["health"]) > 0:
					clear()
					write("Your health: " + db[name]["stats"]["health"])
					write("Enemy health: " + db[whofight]["stats"]["health"])
					input("press enter to attack ")
					doDamage(db[name], db[whofight], name, name)
					doDamage(db[whofight], db[name], name, name)
				if int(db[name]["stats"]["health"]) > 0:
					write("You won! You got " + db[whofight]["stats"]["money"] +
					      " coins")
					db[name]["stats"]["money"] = int(db[name]["stats"]["money"]) + int(
					    db[whofight]["stats"]["money"])
				else:
					print("You died")
			else:
				write("That person does not exist")
		if toDo == "search":
			writeinColor("Who do you want to search for?",
			             color="blue",
			             attr=['dark'])
			searchfor = inputt("")
			if searchfor in db.keys():
				thedata = db[searchfor]
				writeinColor("Name: " + thedata["name"], color="blue", attr=['bold'])
				writeinColor("Health: " + thedata["stats"]["health"] + "/" +
				             thedata["stats"]["maxhealth"],
				             color="red")
				writeinColor("AttackDmg: " + thedata["stats"]["attackDmg"], "green")
				writeinColor("Coins: " + thedata["stats"]["money"], "yellow")
				combitems = {}
				for i in thedata["stats"]["items"]:
					if (combitems[i]):
						combitems[i]+=1
					else:
						combitems[i] = 0
				combitem = [x + " x" + str(combitems[x]) for x in combitems]
				write("Items: " + ", ".join(combitem))
				writeinColor(
				    "shieldPercentage: " + str(thedata["stats"]["shieldPercentage"]),
				    "blue")
				if thedata["banned"]:
					writeinColor("This user has been banned", "red")
			else:
				write("That person does not exist.")
		if toDo == "leaderboard":
			sortby = input("What do you want to sort by? ")
			who = input("What leaderboard? (global/friend)")
			try:
				if who == "global":
					sortedlst = [
					    str(x)
					    for x in sorted([int(db[x]["stats"][sortby])
					                     for x in db.keys()])[::-1]
					]
				else:
					sortedlst = [
					    str(x) for x in sorted(
					        [int(db[x]["stats"][sortby]) for x in db[name]["friends"]] +
					        [int(db[name]["stats"][sortby])])[::-1]
					]
				rank = 1
				lb = []
				for i in sortedlst:
					for j in db.keys():
						if not j in lb and db[j]["stats"][sortby] == i:
							if rank == 1:
								writeinColor("1. " + j + "(" + i + ")", "yellow")
								rank += 1
								lb.append(j)
								break
							elif rank == 2:
								writeinColor("2. " + j + "(" + i + ")", "blue")
								rank += 1
								lb.append(j)
								break
							elif rank == 3:
								writeinColor("3. " + j + "(" + i + ")", "red")
								rank += 1
								lb.append(j)
								break
							else:
								write(str(rank) + ". " + j + "(" + i + ")")
								lb.append(j)
								rank += 1
								break
							print(lb)
				slp(2)
			except NameError:
				pass
		if toDo == "train":
			clear()
			writeinColor("Please select an option to increase: ",
			             color="blue",
			             attr=['bold'])
			write("> Health")
			write("> AttackDmg")
			toDoTrain = input("").lower()
			if toDoTrain == "health":
				#####################################
				#####################################
				#####################################
				write("First, prove yourself")
				slp(0.2)
				from math import inf as infinity
				write(
				    "I have figured out a number between 1 and 100, you'll have 8 tries to figure it out"
				)
				number = getChance(1, 100)
				tries = 8
				while tries > 0:
					guess = int(input("What is your guess: "))
					if guess < number:
						print("The number is greater than that")
						tries = tries - 1
					if guess == number:
						print("You got it correct!")
						tries = 0
						db[name]["stats"]["health"] = str(
						    int(db[name]["stats"]["health"]) + 5)
						if int(db[name]["stats"]["health"]) > int(
						    db[name]["stats"]["maxhealth"]):
							db[name]["stats"]["health"] = db[name]["stats"]["maxhealth"]
						writeinColor("You have " + db[name]["stats"]["health"] + " health",
						             "red")
					if guess > number:
						print("The number is less than that")
						tries = tries - 1
					if tries < 0:
						write("You lost")
			elif toDoTrain == "attackdmg":
				#################################
				#################################
				#################################
				write("First, prove yourself!")
				slp(0.2)
				clear()
				'''from math import inf as infinity
								
								game_state = [[' ',' ',' '],
																						[' ',' ',' '],
																						[' ',' ',' ']]
								players = ['X','O']
								
								def play_move(state, player, block_num):
										if bool(state[int((block_num-1)/3)][(block_num-1)%3]) == bool(' '):
																state[int((block_num-1)/3)][(block_num-1)%3] = player
										else:
												block_num = int(inputt("Block is not empty, ya blockhead! Choose again: "))
												play_move(state, player, block_num)
												
								def copy_game_state(state):
										new_state = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]
										for i in range(3):
												for j in range(3):
														new_state[i][j] = state[i][j]
										return new_state
												
								def check_current_state(game_state):
										# Check if draw
										draw_flag = 0
										for i in range(3):
												for j in range(3):
														if bool(game_state[i][j]) == bool(' '):
																draw_flag = 1
										if bool(draw_flag) == False:
												return None, "Draw"
												
										# Check horizontals
										if (game_state[0][0] == game_state[0][1] and game_state[0][1] == game_state[0][2] and bool(game_state[0][0]) != bool(' ')):
												return game_state[0][0], "Done"
										if (game_state[1][0] == game_state[1][1] and game_state[1][1] == game_state[1][2] and bool(game_state[1][0]) != bool(' ')):
												return game_state[1][0], "Done"
										if (game_state[2][0] == game_state[2][1] and game_state[2][1] == game_state[2][2] and bool(game_state[2][0]) != bool(' ')):
												return game_state[2][0], "Done"
												
												# Check verticals
										if (game_state[0][0] == game_state[1][0] and game_state[1][0] == game_state[2][0] and bool(game_state[0][0]) != bool(' ')):
												return game_state[0][0], "Done"
										if (game_state[0][1] == game_state[1][1] and game_state[1][1] == game_state[2][1] and bool(game_state[0][1]) != bool(' ')):
												return game_state[0][1], "Done"
										if (game_state[0][2] == game_state[1][2] and game_state[1][2] == game_state[2][2] and bool(game_state[0][2]) != bool(' ')):
												return game_state[0][2], "Done"
												
												# Check diagonals
										if (game_state[0][0] == game_state[1][1] and game_state[1][1] == game_state[2][2] and bool(game_state[0][0]) != bool(' ')):
												return game_state[1][1], "Done"
										if (game_state[2][0] == game_state[1][1] and game_state[1][1] == game_state[0][2] and bool(game_state[2][0]) != bool(' ')):
												return game_state[1][1], "Done"
												
										return None, "Not Done"
								
								def print_board(game_state):
										print('----------------')
										print('| ' + str(game_state[0][0]) + ' || ' + str(game_state[0][1]) + ' || ' + str(game_state[0][2]) + ' |')
										print('----------------')
										print('| ' + str(game_state[1][0]) + ' || ' + str(game_state[1][1]) + ' || ' + str(game_state[1][2]) + ' |')
										print('----------------')
										print('| ' + str(game_state[2][0]) + ' || ' + str(game_state[2][1]) + ' || ' + str(game_state[2][2]) + ' |')
										print('----------------')
												
												
								def getBestMove(state, player):
										winner_loser , done = check_current_state(state)
										if done == "Done" and winner_loser == 'O': # If AI won
												return 1
										elif done == "Done" and winner_loser == 'X': # If Human won
												return -1
										elif done == "Draw":		# Draw condition
												return 0
																
										moves = []
										empty_cells = []
										for i in range(3):
												for j in range(3):
														if bool(state[i][j]) == bool(' '):
																empty_cells.append(i*3 + (j+1))
												
										for empty_cell in empty_cells:
												move = {}
												move['index'] = empty_cell
												new_state = copy_game_state(state)
												play_move(new_state, player, empty_cell)
																
												if player == 'O':		# If AI
														result = getBestMove(new_state, 'X')		# make more depth tree for human
														move['score'] = result
												else:
														result = getBestMove(new_state, 'O')		# make more depth tree for AI
														move['score'] = result
																
												moves.append(move)
								
										# Find best move
										best_move = None
										if player == 'O':	 # If AI player
												best = -infinity
												for move in moves:
														if move['score'] > best:
																best = move['score']
																best_move = move['index']
										else:
												best = infinity
												for move in moves:
														if move['score'] < best:
																best = move['score']
																best_move = move['index']
																								
										return best_move
								clear()
								# PLaying
								play_again = 'Y'
								while play_again == 'Y' or play_again == 'y':
										game_state = [[' ',' ',' '],
																						[' ',' ',' '],
																						[' ',' ',' ']]
										current_state = "Not Done"
										write("New Game!")
										print_board(game_state)
										current_player_idx = getChance(0, 1)
										#print(current_player_idx)
										winner = None								
										while current_state == "Not Done":
												if current_player_idx == 0: # Human's turn
														block_choice = int(inputt("Your turn! Choose where to place (1 to 9, first row: 1 2 3, second row: 4 5 6 etc.): "))
														play_move(game_state ,players[current_player_idx], block_choice)
												else:	 # AI's turn
														block_choice = getBestMove(game_state, players[current_player_idx])
														play_move(game_state ,players[current_player_idx], block_choice)
														print("AI plays move: " + str(block_choice))
												print_board(game_state)
												winner, current_state = check_current_state(game_state)
												if winner != None:
														write(str(winner) + " won!")
												else:
														current_player_idx = (current_player_idx + 1)%2
												if winner == "o" or winner == "O":
														write("I'm sorry, but you lost.")
														runMenu("mainMenu")
												if current_state == "Draw":
														print("Draw!")
														runMenu("mainMenu")
												play_again = "N"'''

				#								bot_choice = ["steal", "share"][getChance(0, 1)]
				#								write("Choose an option:", addnewline = False); writeinColor("steal [chance to get attack damage, but also high chance to lose it.]", color="green", attr=["bold"], addnewline = False); write("or", addnewline = False); writeinColor("share [chance to get 2 atk damage, but also chance to lose 1 atk damage.]", color="green", attr=["bold"]);
				#								user_choice = input().lower()
				#								if not (user_choice == "steal" or user_choice == "share"):
				#										write("Sorry, that is not an option.")
				#										slp(1)
				#										runMenu("mainMenu")
				#								if (bot_choice == "steal" and user_choice == "steal"):
				#										write("You both stole from each other, hence no one won anything.")
				#								elif (bot_choice == "steal" and user_choice == "share"):
				#										write("The other person stole from you! You lost 1 atk damage.")
				#										db[name]["stats"]["attackDmg"] = str(int(db[name]["stats"][#"attackDmg"]) - 1)
				#							elif (bot_choice == "share" and user_choice == "steal"):
				#									write("You stole from the other person, but they tried to share with you#. You stole 1 attack damage from them.")
				#								db[name]["stats"]["attackDmg"] = str(int(db[name]["stats"]["att#ackDmg"]) + 1)
				#					elif (bot_choice == "share" and user_choice == "share"):
				#							write("You both were kind, and shared. You both got 2 atk damage!")
				#							db[name]["stats"]["attackDmg"] = str(int(db[name]["stats"]["attackDmg"]) + 2)
				#					slp(1)
				#					if int(db[name]["stats"]["attackDmg"]) < 1:
				#							db[name]["stats"]["attackDmg"] = "1"
				def dostuff():
					import random
					wallsize = random.randint(5, 20)
					wallsize2 = random.randint(5, 20)
					numappples = 1
					snakecoords = [[0, 0]]
					applecoord = []
					for _ in range(numappples):
						addapplecoord = [
						    random.randint(0, wallsize),
						    random.randint(0, wallsize2)
						]
						while addapplecoord in snakecoords or addapplecoord in applecoord:
							addapplecoord = [
							    random.randint(0, wallsize),
							    random.randint(0, wallsize2)
							]
						applecoord.append(addapplecoord)
					movedirs = ["U"]
					for ycord in range(wallsize2, -1, -1):
						for xcord in range(wallsize + 1):
							if [xcord, ycord] == snakecoords[0]:
								print("✅", end="")
							elif [xcord, ycord] in snakecoords:
								print("🟩", end="")
							elif [xcord, ycord] in applecoord:
								print("🟥", end="")
							else:
								print("⬛", end="")
						print()
					while True:
						direc = movedirs[0]
						curkey = getkey()
						if curkey == keys.LEFT:
							direc = "L"
						if curkey == keys.RIGHT:
							direc = "R"
						if curkey == keys.UP:
							direc = "U"
						if curkey == keys.DOWN:
							direc = "D"
						os.system("clear")
						if False:
							pass
						else:
							prevsnake = eval(str(snakecoords.copy()))
							movedirs = [direc] + movedirs[:-1]
							for idx, j in enumerate(movedirs):
								if j == "U":
									snakecoords[idx][1] += 1
								elif j == "D":
									snakecoords[idx][1] -= 1
								elif j == "R":
									snakecoords[idx][0] += 1
								elif j == "L":
									snakecoords[idx][0] -= 1
						uniquecoords = []
						for jjj in snakecoords:
							if not jjj in uniquecoords:
								uniquecoords.append(jjj)
							if jjj[0] < 0 or jjj[0] > wallsize or jjj[1] < 0 or jjj[
							    1] > wallsize2:
								write("Game Over, score {}".format(len(snakecoords) - 1))
								write("Converting score to " +
								      str((len(snakecoords) - 1) // 2) + " attackDmg")
								slp(1)
								db[name]["stats"]["attackDmg"] = str(
								    int(db[name]["stats"]["attackDmg"]) +
								    (len(snakecoords) - 1) // 2)
								for ycord in range(wallsize2, -1, -1):
									for xcord in range(wallsize + 1):
										if [xcord, ycord] == prevsnake[0]:
											print("❎", end="")
										elif [xcord, ycord] in prevsnake:
											print("🟩", end="")
										elif [xcord, ycord] in applecoord:
											print("🟥", end="")
										else:
											print("⬛", end="")
									print()
								return
						if len(uniquecoords) != len(snakecoords):
							print("Game Over, score {}".format(len(snakecoords) - 1))
							write("Converting score to " + str((len(snakecoords) - 1) // 2) +
							      " attackDmg")
							slp(1)
							db[name]["stats"]["attackDmg"] = str(
							    int(db[name]["stats"]["attackDmg"]) +
							    (len(snakecoords) - 1) // 2)
							for ycord in range(wallsize2, -1, -1):
								for xcord in range(wallsize + 1):
									if [xcord, ycord] == prevsnake[0]:
										print("❎", end="")
									elif [xcord, ycord] in prevsnake:
										print("🟩", end="")
									elif [xcord, ycord] in applecoord:
										print("🟥", end="")
									else:
										print("⬛", end="")
								print()
							return
						if snakecoords[0] in applecoord:
							last = snakecoords[-1].copy()
							if movedirs[-1] == "D":
								last[1] += 1
							elif movedirs[-1] == "U":
								last[1] -= 1
							elif movedirs[-1] == "R":
								last[0] -= 1
							else:
								last[0] += 1
							snakecoords.append(last)
							movedirs.append(movedirs[-1])
							if len(snakecoords) == (wallsize + 1) * (wallsize2 + 1):
								print("You win!")
								write("Converting score to " +
								      str((len(snakecoords) - 1) // 2) + " attackDmg")
								slp(1)
								db[name]["stats"]["attackDmg"] = str(
								    int(db[name]["stats"]["attackDmg"]) +
								    (len(snakecoords) - 1) // 2)
								for ycord in range(wallsize2, -1, -1):
									for xcord in range(wallsize + 1):
										if [xcord, ycord] == snakecoords[0]:
											print("✅", end="")
										elif [xcord, ycord] in snakecoords:
											print("🟩", end="")
										elif [xcord, ycord] in applecoord:
											print("🟥", end="")
										else:
											print("⬛", end="")
									print()
								return
							applecoord.remove(snakecoords[0])
							if len(snakecoords) + len(applecoord) == (wallsize +
							                                          1) * (wallsize2 + 1):
								pass
							else:
								addapplecoord = [
								    random.randint(0, wallsize),
								    random.randint(0, wallsize2)
								]
								while addapplecoord in snakecoords or addapplecoord in applecoord:
									addapplecoord = [
									    random.randint(0, wallsize),
									    random.randint(0, wallsize2)
									]
								applecoord.append(addapplecoord)
						for ycord in range(wallsize2, -1, -1):
							for xcord in range(wallsize + 1):
								if [xcord, ycord] == snakecoords[0]:
									print("✅", end="")
								elif [xcord, ycord] in snakecoords:
									print("🟩", end="")
								elif [xcord, ycord] in applecoord:
									print("🟥", end="")
								else:
									print("⬛", end="")
							print()

				dostuff()
				runMenu("mainMenu")
				#db[name]["stats"]["attackDmg"] = str(int(db[name]["stats"]["attackDmg"]) + 1)
			else:
				clear()
				write("Sorry! I don't know how to help you train " + toDoTrain + "!")
		elif toDo == "ally":
			people = db.keys()
			toadd = input("Who would you like to ally? ")
			if toadd in people and not db[name]["name"] in db[toadd]["friendreqgot"]:
				db[toadd]["friendreqgot"].append(db[name]["name"])
			elif toadd in people and db[name]["name"] in db[toadd]["friendreqgot"]:
				while True:
					try:
						db[toadd]["friendreqgot"].remove(db[name]["name"])
					except:
						break

				db[toadd]["friends"].append(db[name]["name"])
				db[name]["friends"].append(toadd)
			else:
				write("That person does not exist")
		elif toDo == "shop":
			toNextWhere = "shop"
		elif toDo == "checkstats":
			writeinColor("Name: " + db[name]["name"], color="blue", attr=['bold'])
			writeinColor("Health: " + db[name]["stats"]["health"] + "/" +
			             db[name]["stats"]["maxhealth"],
			             color="red")
			writeinColor("AttackDmg: " + db[name]["stats"]["attackDmg"], "green")
			writeinColor("Coins: " + db[name]["stats"]["money"], "yellow")
			combitems = {}
			for i in db[name]["stats"]["items"]:
				if (i in combitems):
					combitems[i]+=1
				else:
					combitems[i] = 1
			combitem = [x + " x" + str(combitems[x]) for x in combitems]
			write("Items: " + ", ".join(combitem))
			writeinColor(
			    "shieldPercentage: " + str(db[name]["stats"]["shieldPercentage"]),
			    "blue")
		elif toDo == "Horse":
			writeinColor("Horse Stats: ")
		elif toDo == "dungeons":
			toNextWhere = "dungeons"
		elif toDo == "leave":
			clear()
			write("Bye, and see you next time!")
			quit()
		slp(2)
		runMenu(toNextWhere)
	elif where == "dungeons":
		if db[name]["dungeonLevel"] == "1":
			monsters = [{
			    "name": "zombie",
			    "stats": {
			        "health": "10",
			        "maxhealth": "10",
			        "attackDmg": "1",
			        "shieldPercentage": "0",
			        "moneyDrop": "1",
			        "items": []
			    },
			    "chance": "70"
			}, {
			    "name": "radioactive lizard",
			    "stats": {
			        "health": "10",
			        "maxhealth": "10",
			        "attackDmg": "2",
			        "shieldPercentage": "0",
			        "moneyDrop": "3",
			        "items": []
			    },
			    "chance": "20"
			}, {
			    "name": "bionic skeleton",
			    "stats": {
			        "health": "8",
			        "maxhealth": "8",
			        "attackDmg": "4",
			        "shieldPercentage": "3",
			        "moneyDrop": "6",
			        "items": []
			    },
			    "chance": "9"
			}, {
			    "name": "The Terrorizer [Boss]",
			    "stats": {
			        "health": "20",
			        "maxhealth": "20",
			        "attackDmg": "8",
			        "shieldPercentage": "12",
			        "moneyDrop": "20",
			        "items": ["Blade of Weakness"]
			    },
			    "chance": "1"
			}]
		elif db[name]["dungeonLevel"] == "2":
			monsters = [{
			    "name": "Dracanae",
			    "stats": {
			        "health": "15",
			        "maxhealth": "15",
			        "attackDmg": "10",
			        "shieldPercentage": "6",
			        "moneyDrop": "14",
			        "items": ["Teeth of Poison"]
			    },
			    "chance": "60"
			}, {
			    "name": "Giant",
			    "stats": {
			        "health": "30",
			        "maxhealth": "30",
			        "attackDmg": "5",
			        "shieldPercentage": "20",
			        "moneyDrop": "30",
			        "items": ["Club of the Old Giants"]
			    },
			    "chance": "28"
			}, {
			    "name": "Hellhound",
			    "stats": {
			        "health": "15",
			        "maxhealth": "15",
			        "attackDmg": "12",
			        "shieldPercentage": "10",
			        "moneyDrop": "55",
			        "items": ["Shadow Travel"]
			    },
			    "chance": "8"
			}, {
			    "name": "Hydra [Boss]",
			    "stats": {
			        "health": "30",
			        "maxhealth": "50",
			        "attackDmg": "15",
			        "shieldPercentage": "10",
			        "moneyDrop": "115",
			        "items": ["Hydra Heal"]
			    },
			    "chance": "4"
			}]
			#after items added add Teeth of Poison (decreases enemy health by floor(1%) every hit) to Dracanae, add Club of the Old Giants (10% chance of dealing ceil(250% more damage)), add Shadow Travel (20% chance dogding attack, 5% chance heal 10% of (maxhealth - currentHealth)), add Hydra Heal (25% chance of healing 15% (maxhealth - currentHealth), 3% chance to make one attack ineffective, 1% chance to do 600% damage)
		elif db[name]["dungeonLevel"] == "3":
			monsters = [{
			    "name": "Illithid",
			    "stats": {
			        "health": "60",
			        "maxhealth": "60",
			        "attackDmg": "12",
			        "shieldPercentage": "25",
			        "moneyDrop": "120",
			        "items": []
			    },
			    "chance": "50"
			}, {
			    "name": "Vampire",
			    "stats": {
			        "health": "80",
			        "maxhealth": "100",
			        "attackDmg": "10",
			        "shieldPercentage": "15",
			        "moneyDrop": "125",
			        "items": ["Blood Drinker"]
			    },
			    "chance": "30"
			}, {
			    "name": "Warforged",
			    "stats": {
			        "health": "120",
			        "maxhealth": "120",
			        "attackDmg": "15",
			        "shieldPercentage": "30",
			        "moneyDrop": "140",
			        "items": ["Warforged Sword"]
			    },
			    "chance": "10"
			}, {
			    "name": "Wizard",
			    "stats": {
			        "health": "30",
			        "maxhealth": "100",
			        "attackDmg": "20",
			        "shieldPercentage": "1",
			        "moneyDrop": "160",
			        "items": ["Wizard's Staff"]
			    },
			    "chance": "8"
			}, {
			    "name": "Golem [Boss]",
			    "stats": {
			        "health": "200",
			        "maxhealth": "200",
			        "attackDmg": "25",
			        "shieldPercentage": "30",
			        "moneyDrop": "200",
			        "items": ["Golem Smash"]
			    },
			    "chance": "2"
			}]
			#vampire add item Blood Drinker, has a 20% chance to drain randint(1-5%) of victim's health, and add it to themselves. Add Warforged Sword, has a 10% chance of ignoreing 50% of opponent's shieldPercentage. Wizard's Staff, has a 5% chance to deal 1000% as much damage, and a 10% chance to confuse the opponent-- do wizarddamage + db[name]damage to the db[name]. For Golem add golem smash, has opponentshieldPercentage percent chance to deal opponenthealth percent damage (if less than 100, deal 100 + opponenthealth percent)
		elif db[name]["dungeonLevel"] == "4":
			monsters = [{
			    "name": "Fenrir",
			    "stats": {
			        "health": "200",
			        "maxhealth": "200",
			        "attackDmg": "30",
			        "shieldPercentage": "35",
			        "moneyDrop": "300",
			        "items": []
			    },
			    "chance": "60"
			}, {
			    "name": "Jormungandr",
			    "stats": {
			        "health": "300",
			        "maxhealth": "300",
			        "attackDmg": "40",
			        "shieldPercentage": "30",
			        "moneyDrop": "400",
			        "items": []
			    },
			    "chance": "20"
			}, {
			    "name": "Jotnar",
			    "stats": {
			        "health": "600",
			        "maxhealth": "600",
			        "attackDmg": "20",
			        "shieldPercentage": "45",
			        "moneyDrop": "450",
			        "items": []
			    },
			    "chance": "15"
			}, {
			    "name": "Norns [Boss]",
			    "stats": {
			        "health": "210",
			        "maxhealth": "210",
			        "attackDmg": "100000000000000000000000000000000000000",
			        "shieldPercentage": "0",
			        "moneyDrop": "500",
			        "items": []
			    },
			    "chance": "5"
			}]
			#Jormungandr- Encircle 2% chance of dealing 100% more damage. Norns- Sealed Fate	1% chance of just straight up killing the opponent. 3% chance of setting health back to maxhealth. (If it survives its first attack somehow-) ALL ABILITIES ARE MONSTER ONLY :0
		elif db[name]["dungeonLevel"] == "5":
			monsters = [{
			    "name": "Cerberus",
			    "stats": {
			        "health": "750",
			        "maxhealth": "780",
			        "attackDmg": "80",
			        "shieldPercentage": "10",
			        "moneyDrop": "600",
			        "items": []
			    },
			    "chance": "60"
			}, {
			    "name": "Tartarus",
			    "stats": {
			        "health": "1000",
			        "maxhealth": "1200",
			        "attackDmg": "80",
			        "shieldPercentage": "20",
			        "moneyDrop": "800",
			        "items": []
			    },
			    "chance": "25"
			}, {
			    "name": "Charybdis and Scylla",
			    "stats": {
			        "health": "1200",
			        "maxhealth": "1200",
			        "attackDmg": "100",
			        "shieldPercentage": "30",
			        "moneyDrop": "1200",
			        "items": []
			    },
			    "chance": "13"
			}, {
			    "name": "Surtur [Boss]",
			    "stats": {
			        "health": "5000",
			        "maxhealth": "5000",
			        "attackDmg": str(300 + int(db[name]["stats"]["health"]) / 2),
			        "shieldPercentage": "40",
			        "moneyDrop": "1200",
			        "items": []
			    },
			    "chance": "2"
			}]
			#Cerberus can turn into	Tartarus (monster only ability), Charybdis and Scylla: WhirlPool, Bite: 10% chance use Bite, 10% do 50% more damage. Surtur: START RAGNORAK, 10% chance to just kill victim (only used once ALL ABILITIES ARE MONSTER ONLY)
		chanceNumber = getChance(1, 100)
		chanceTotal = 0
		selectedMonster = ""
		for i in range(len(monsters)):
			if chanceNumber <= int(
			    monsters[i]["chance"]) + chanceTotal and chanceNumber >= chanceTotal:
				selectedMonster = monsters[i]
			chanceTotal += int(monsters[i]["chance"])
		whoseTurn = db[name]
		#print(selectedMonster["stats"], selectedMonster["name"])
		while not (int(db[name]["stats"]["health"]) <= 0
		           or int(selectedMonster["stats"]["health"]) <= 0):
			clear()
			writeinColor(name, color="blue", attr=['bold', 'dark'], addnewline=False)
			write("is on dungeon level " + db[name]["dungeonLevel"])
			if whoseTurn == db[name]:
				isvaliddo = False
				while(not isvaliddo):
					write("You have ", addnewline=False)
					writeinColor(db[name]["stats"]["health"] + "/" +
					             db[name]["stats"]["maxhealth"],
					             color="red",
					             addnewline=False)
					write("health.")
					write("Your enemy (", addnewline=False)
					writeinColor(selectedMonster["name"],
					             color="red",
					             attr=['bold', 'dark'],
					             addnewline=False)
					write(") has ", addnewline=False)
					writeinColor(selectedMonster["stats"]["health"] + "/" +
					             selectedMonster["stats"]["maxhealth"],
					             color="red",
					             addnewline=False)
					write(" health.")
					write("What do you want to do?")
					writeinColor("> Attack", attr=['dark'], color="green")
					writeinColor("> Use", color="magenta")
					writeinColor("> Escape", color="red", addnewline = False)
					toDoBattle = inputt("").lower()
					if toDoBattle == "attack":
						doDamage(db[name], selectedMonster, name, db[name])
						isvaliddo = True
						whoseTurn = selectedMonster
					elif toDoBattle == "use":
						writeinColor("Current items:", color="magenta", attr=['dark'])
						combitems = {}
						for i in db[name]["stats"]["items"]:
							if (i in combitems):
								combitems[i]+=1
							else:
								combitems[i] = 1
						combitem = [x + " x" + str(combitems[x]) for x in combitems if "Spell of Asclepius" in x]
						write("Healing items: " + ", ".join(combitem))
						write("What do you want to use?")
						toUseBattle = input("")
						#print(db[name]["stats"]["items"])
						while not (toUseBattle in db[name]["stats"]["items"]
						           or toUseBattle == "quit"):
							write("you do not have that")
							toUseBattle = inputt("").lower()
						if toUseBattle == "spell of asclepius (level 1)":
							db[name]["stats"]["health"] = str(
							    int(db[name]["stats"]["health"]) +
							    int(db[name]["stats"]["maxhealth"]) // 20)
							if int(db[name]["stats"]["health"]) > int(
							    db[name]["stats"]["maxhealth"]):
								db[name]["stats"]["health"] = db[name]["stats"]["maxhealth"]
							db[name]["stats"]["items"].remove("Spell of Asclepius (Level 1)")
							doDamage(db[name], selectedMonster, name, db[name])
						if (toUseBattle == "spell of asclepius (level 2)"):
							db[name]["stats"]["health"] = str(
								int(db[name]["stats"]["health"]) +
								int(db[name]["stats"]["maxhealth"]) * 2 // 3)
							if int(db[name]["stats"]["health"]) > int(
								db[name]["stats"]["maxhealth"]):
								db[name]["stats"]["health"] = db[name]["stats"]["maxhealth"]
							if (getChance(1, 20) == 1):
								db[name]["stats"]["shieldPercentage"] = str(int(int(db[name]["stats"]["shieldPercentage"]) * 1.04))
							if (getChance(1, 25) == 1):
								selectedMonster["stats"]["health"] = int(int(selectedMonster["stats"]["health"]) - int(selectedMonster["stats"]["maxhealth"]) // 20)
								if (int(selectedMonster["stats"]["health"]) <= 0):
									write("Good job! You won against a", addnewline=False)
									writeinColor(selectedMonster["name"],
															 color="red",
															 attr=['dark', 'bold'],
															 addnewline=False)
									write(", and got ", addnewline=False)
									writeinColor(selectedMonster["stats"]["moneyDrop"],
															 color="yellow",
															 attr=['bold'],
															 addnewline=False)
									write(" coins!")
									write(str(selectedMonster["stats"]["items"]))
									db[name]["stats"]["money"] = str(
											int(db[name]["stats"]["money"]) +
											int(selectedMonster["stats"]["moneyDrop"]))
									for i in range(len(selectedMonster["stats"]["items"])):
										db[name]["stats"]["items"].append(selectedMonster["stats"]["items"][i])
									clear()
									if "[Boss]" in selectedMonster["name"]:
										if db[name]["dungeonLevel"] == "1":
											db[name]["dungeonLevel"] = "2"
										elif db[name]["dungeonLevel"] == "2":
											db[name]["dungeonLevel"] = "3"
										elif db[name]["dungeonLevel"] == "3":
											db[name]["dungeonLevel"] = "4"
										elif db[name]["dungeonLevel"] == "4":
											db[name]["dungeonLevel"] = "5"
											write(
													"You descend into the depths of the unknown, but suddenly, you trip and fall through the ground as it opens up underneath you. You have entered the Dimension of the Circle. You have slain all but the last, most powerful member of the Circle. Nothing will stop him from annihilating you in revenge now. It is a matter of life or death, the future of the whole universe weighing upon you. Now, for the greatest challenge yet, you must face the ones dark enough to exist in the Dimension of the Circle. Act quickly, for when time runs out, the universe will fall to the Circle. Only time will tell. Will you defeat the Circle, or will you lie dead like your comrades, waiting for the day where the Circle will fall? Time is ticking, for now nothing except you will stop the Circle from starting its horrid reign."
											)
											slp(6)
										elif db[name]["dungeonLevel"] == "5":
											write(
													"Surtur is defeated, for now. Ragnorak is delayed, and you have prevailed over the Circle, for the first time in millions of years."
											)
											slp(1)
											clear()
									#					db[name]["dungeonLevel"] = "6"
									runMenu("dungeons")
								elif (getChance(1, 100) == 1):
									selectedMonster["stats"]["health"] = max(int(selectedMonster["stats"]["maxhealth"]), int(int(selectedMonster["stats"]["health"]) + int(selectedMonster["stats"]["maxhealth"]) * 0.1))
							db[name]["stats"]["items"].remove("Spell of Asclepius (Level 2)")
							doDamage(db[name], selectedMonster, name, db[name])
						if toUseBattle == "quit":
							break
						else:
							isvaliddo = True
							whoseTurn = selectedMonster
					elif toDoBattle == "escape":
						runMenu("mainMenu")
			elif (whoseTurn == selectedMonster):
				doDamage(selectedMonster, db[name], name, db[name])
				whoseTurn = db[name]
			if int(selectedMonster["stats"]["health"]) <= 0:
				write("Good job! You won against a", addnewline=False)
				writeinColor(selectedMonster["name"],
				             color="red",
				             attr=['dark', 'bold'],
				             addnewline=False)
				write(", and got ", addnewline=False)
				writeinColor(selectedMonster["stats"]["moneyDrop"],
				             color="yellow",
				             attr=['bold'],
				             addnewline=False)
				write(" coins!")
				write(str(selectedMonster["stats"]["items"]))
				db[name]["stats"]["money"] = str(
				    int(db[name]["stats"]["money"]) +
				    int(selectedMonster["stats"]["moneyDrop"]))
				for i in range(len(selectedMonster["stats"]["items"])):
					db[name]["stats"]["items"].append(selectedMonster["stats"]["items"][i])
				clear()
				if "[Boss]" in selectedMonster["name"]:
					if db[name]["dungeonLevel"] == "1":
						db[name]["dungeonLevel"] = "2"
					elif db[name]["dungeonLevel"] == "2":
						db[name]["dungeonLevel"] = "3"
					elif db[name]["dungeonLevel"] == "3":
						db[name]["dungeonLevel"] = "4"
					elif db[name]["dungeonLevel"] == "4":
						db[name]["dungeonLevel"] = "5"
						write(
						    "You descend into the depths of the unknown, but suddenly, you trip and fall through the ground as it opens up underneath you. You have entered the Dimension of the Circle. You have slain all but the last, most powerful member of the Circle. Nothing will stop him from annihilating you in revenge now. It is a matter of life or death, the future of the whole universe weighing upon you. Now, for the greatest challenge yet, you must face the ones dark enough to exist in the Dimension of the Circle. Act quickly, for when time runs out, the universe will fall to the Circle. Only time will tell. Will you defeat the Circle, or will you lie dead like your comrades, waiting for the day where the Circle will fall? Time is ticking, for now nothing except you will stop the Circle from starting its horrid reign."
						)
					elif db[name]["dungeonLevel"] == "5":
						write(
						    "Surtur is defeated, for now. Ragnorak is delayed, and you have prevailed over the Circle, for the first time in millions of years."
						)
						slp(1)
						clear()
	#					db[name]["dungeonLevel"] = "6"
				runMenu("dungeons")
		else:
			write("You died. Will respawn soon.")
			write("5")
			slp(1)
			write("4")
			slp(1)
			write("3")
			slp(1)
			write("2")
			slp(1)
			write("1")
			slp(1)
			write("Respawning .  .  .")
			db[name]["stats"]["health"] = db[name]["stats"]["maxhealth"]
			slp(2)
			runMenu("mainMenu")
	elif where == "shop":
		clear()
		write("Welcome to the shop,", addnewline=False)
		writeinColor(name, color="red", attr=['dark', 'bold'], addnewline=False)
		write("! Here are the things you can buy! You have", addnewline=False)
		writeinColor(str(db[name]["stats"]["money"]),
		             color="yellow",
		             attr=['bold'],
		             addnewline=False)
		write("coins to spend.")
		itemsinShop = [{
		    "name": "Sword of Strength",
		    "description":
		    "the Sword of Strength was discovered in the depths of the mystical cave called ιερό του άρχοντα, meaning Shrine of the Lord in the Old Language (Greek). This special items grants its user 20% more damage and a 3% chance of blocking (deflecting) attacks more than or equal to 10% the User's health.",
		    "cost": "300",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Spell of Asclepius (Level 1)",
		    "description":
		    "This artifact was found in the Caverns of Asclepius (God of Healing), and can supply the user with 5% of maxhealth added to their health (health cannot go over maxhealth) once a round.",
		    "cost": "100",
		    "type": "usable",
		    "usability": "1"
		}, {
		    "name": "Spell of Asclepius (Level 2)",
		    "description":
		    "This artifact was found hidden behind the statue of Asclepius in the Caverns of Asclepius (God of Healing). It can only be used once per turn. When used, the user gets 15% of their maxHealth added to their health (health cannot be over maxhealth), and has a 5% chance of increase shieldPercentage by 5% for that round, and a 4% chance of dealing 5% of opponent maxHealth to opponent, but it has a 1% chance of healing the opponent of 10% maxhealth.",
		    "cost": "300",
		    "type": "usable",
		    "usability": "1"
		}, {
		    "name": "Teeth of Poison",
		    "description":
		    "Originally found by (dead) adventerurs in the Dungeons, but lost in their dead, cold, hands, only to be found by many adventerurs that then died again, the Teeth of Poison is notorious for its ability to poison another. It was made by Akhlys, the God of Poison. It decreases the enemy's health by floor(1%) every hit.",
		    "cost": "600",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Sword of Resilience (Level 3)",
		    "description":
		    "the Sword of Resilience was discovered in the mythical temple called ναός της δύναμης (Temple of Strength) in the Old Language. Nothing is known of the origins of the sword or the temple. The sword gives the user a 50% damage boost when the user falls below 50% health",
		    "cost": "500",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Club of the Old Giants",
		    "description":
		    "Behold, the Old Giants, the once peaceful beasts roaming the land, turned evil, wrecking havoc everywhere. This club was found by brave adventerurs that went in the Dungeons (and never resurfaced). Crafted by Haphaestus. Gives the user a 10% chance of dealing ceil(250%) more damage.",
		    "cost": "900",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Shadow Travel",
		    "description":
		    "The Hellhounds travel without notice, and prey and kill all those who are near them. Their prey are dead before they catch sight of them. Shadow Travelling allows the user a 20% chance of dogding an attack, and a 5% chance to heal 10% of (maxhealth - health)",
		    "cost": "1000",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Hydra Heal",
		    "description":
		    "The Legendary Hydra, one of the evil members of the Circle have this powerful weapon at hand. Hydras as notorious for being near inkillable, as if you kill its head, two more spawn in its place. Nearly everyone who faces this cruel creature has died in its grips. It grants the user a 25% chance of healing 15% (maxhealth - health), 3% chance to make an attack ineffective, and a 5% chance to do 600% damage.",
		    "cost": "2300",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Blade of Weakness",
		    "description":
		    "The Terrorizer, the Guardian of the First Gate and the first Member of the Circle, beholds the one and only weapon in the First Dungeon. This weapon decreases damage of victim by 2% for that round on each hit.",
		    "cost": "200",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Blood Drinker",
		    "description":
		    "has a 20% chance to drain randint(1-5%) of victim's health, and add it to themselves",
		    "cost": "1500",
		    "type": "usable",
		    "usability": "1"
		}, {
		    "name": "Warforged Sword",
		    "description":
		    "has a 10% chance of ignoreing 50% of opponent's shieldPercentage.",
		    "cost": "920",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Wizard's Staff",
		    "description":
		    "has a 5% chance to deal 1000% as much damage, and a 10% chance to confuse the opponent-- do wizarddamage + db[name]damage to the db[name]",
		    "cost": "4000",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "Golem Smash",
		    "description":
		    "has opponentshieldPercentage percent chance to deal opponenthealth percent damage",
		    "cost": "5000",
		    "type": "alwaysActive",
		    "usability": None
		}, {
		    "name": "+5 max health",
		    "description": "+5 max health",
		    "cost": "500",
		    "type": "usable",
		    "usability": None
		}, {
		    "name": "+50 max health",
		    "description": "+50 max health",
		    "cost": "4000",
		    "type": "usable",
		    "usability": None
		}, {
		    "name": "+200 max health",
		    "description": "+200 max health",
		    "cost": "15000",
		    "type": "usable",
		    "usability": None
		}]  #go consult kathy, she's the creative director or me if you want ee
		#after itemsinShop are defined, we will add: name, and when they want to buy it, they enter the name, and description replaces the screen, and ask if they want to buy it. if so, buy it. In DoDamage, we will create list itemsPossible and we write the item **names**. we will then check if they have item with name name in their item-ventory. type is if its usable or always active. usability describes usability IF it is usable. else it is None. After this itemsinShop is copied to doDamage, the tag 'usedinRound' will be addeed, set to zero, and will count if it is over. for alwaysActive, usedinRound will be None.
		#after items added add Teeth of Poison (decreases enemy health by floor(1%) every hit) to Dracanae, add Club of the Old Giants (10% chance of dealing ceil(250% more damage)), add Shadow Travel (20% chance dogding attack, 5% chance heal 10% of (maxhealth - currentHealth)), add Hydra Heal (25% chance of healing 15% (maxhealth - currentHealth), 3% chance to make one attack ineffective, 5% chance to do 600% damage)
		largestlenofshopName = []
		for i in range(len(itemsinShop)):
			largestlenofshopName.append(
			    len(itemsinShop[i]["name"] + ":" + itemsinShop[i]["cost"] +
			        "coins."))
		largestlenofshopName = max(largestlenofshopName)
		#print(largestlenofshopName)
		for i in range(len(itemsinShop)):
			write(itemsinShop[i]["name"] + ":", addnewline=False)
			for k in range(largestlenofshopName -
			               len(itemsinShop[i]["name"] + ":" +
			                   itemsinShop[i]["cost"] + "coins.")):
				write(" ", addnewline=False)
			writeinColor(itemsinShop[i]["cost"],
			             color="blue",
			             attr=['dark', 'bold'],
			             addnewline=False)
			write("coins.")
			write("")
		tobuy = inputt("What do you want to buy? None for none")
		if tobuy.lower() == "none":
			runMenu("mainMenu")
		write("Item", addnewline=False)
		writeinColor(itemsinShop[findindex(tobuy, itemsinShop)]["name"],
		             color="blue",
		             attr=['dark', 'bold'],
		             addnewline=False)
		write("has description: " +
		      itemsinShop[findindex(tobuy, itemsinShop)]["description"])
		write("----------------------------")
		tobuyConfirmation = inputt(
		    "Do you still want to buy " +
		    itemsinShop[findindex(tobuy, itemsinShop)]["name"] +
		    "? (y/n yes/no)").lower()
		if tobuyConfirmation == "no" or tobuyConfirmation == "n":
			goback = inputt("Do you want to stay or go back?").lower()
			if goback == "stay":
				runMenu("shop")
			elif goback == "go back":
				runMenu("mainMenu")
			else:
				write("Please enter either", addnewline=False)
				writeinColor(" stay ",
				             color="red",
				             attr=['bold', 'dark'],
				             addnewline=False)
				write(" or ", addnewline=False)
				writeinColor(" go back ",
				             addnewline=False,
				             color="red",
				             attr=['dark', 'bold'])
				write(".")
				runMenu("shop")
		if int(db[name]["stats"]["money"]) - int(itemsinShop[findindex(
		    tobuy, itemsinShop)]["cost"]) > 0 and (
		        itemsinShop[findindex(tobuy, itemsinShop)]["type"] !=
		        "alwaysActive" or (not tobuy in db[name]["stats"]["items"])):
			db[name]["stats"]["money"] = str(
			    int(db[name]["stats"]["money"]) -
			    int(itemsinShop[findindex(tobuy, itemsinShop)]["cost"]))
			db[name]["stats"]["items"].append(tobuy)
			write("Bought " + tobuy + ", You have " + db[name]["stats"]["money"] +
			      " coins left")
			if tobuy == "+5 max health":
				db[name]["stats"]["maxhealth"] = str(
				    int(db[name]["stats"]["maxhealth"]) + 5)
			if tobuy == "+50 max health":
				db[name]["stats"]["maxhealth"] = str(
				    int(db[name]["stats"]["maxhealth"]) + 50)
			if tobuy == "+200 max health":
				db[name]["stats"]["maxhealth"] = str(
				    int(db[name]["stats"]["maxhealth"]) + 200)
		elif (itemsinShop[findindex(tobuy, itemsinShop)]["type"] == "alwaysActive"
		      and tobuy in db[name]["stats"]["items"]):
			write("You can't buy an always active item twice.")
		else:
			write("You don't have enough coins.")
		goback = inputt("Do you want to stay or go back?").lower()
		if goback == "stay":
			runMenu("shop")
		elif goback == "go back":
			runMenu("mainMenu")
		else:
			write("Please enter either", addnewline=False)
			writeinColor(" stay ",
			             color="red",
			             attr=['bold', 'dark'],
			             addnewline=False)
			write(" or ", addnewline=False)
			writeinColor(" go back ",
			             addnewline=False,
			             color="red",
			             attr=['dark', 'bold'])
			write(".")
			runMenu("shop")


# MAIN

character = {
    "name": "No Name",
    "stats": {
        "health": "100",
        "maxhealth": "100",
        "attackDmg": "1",
        "shieldPercentage": "0",
        "money": "0",
        "items": []
    },
    "password": "",
    "dungeonLevel": "1",
    "banned": False,
    "friends": [],
    "friendreqgot": [],
    "speed": "5"
}
writeinColorstart(
    "Please do not use this version, as if you do, your account may be suspended.",
    color="red",
    attr=['bold', 'underline'],
    addnewline=False)

writeinColorstart(" Hello there! Welcome to RAGNORAK. Please enter a name.",
                  color="cyan",
                  attr=['bold'])
name = input(">> ")
if isinDB(name):
	if not db[name]["banned"]:
		db[name] = db[name]
		writeinColorstart("Please enter your password: ", "green")
		toPassword = input(">> ")
		if not toPassword == db[name]["password"]:
			clear()
			writestart("I'm sorry, but that is incorrect.")
			quit()
	else:
		writeinColorstart("You have been banned", "red")
else:
	db[name] = character
	db[name]["name"] = name
	writestart("Please enter a password: ")
	toNewPassword = input(">> ")
	writestart("Please confirm that password: ")
	toNewPasswordConfirm = input(">> ")
	if not toNewPassword == toNewPasswordConfirm:
		clear()
		write("I'm sorry, but those don't match.")
		quit()
	else:
		newAccountConfirmation = inputt(
		    "Are you sure you want to make this new account?", start=True).lower()
		if not newAccountConfirmation == "yes":
			clear()
			writestart("Okay!")
			del db[db[name]["name"]]
			quit()
		db[name]["password"] = toNewPassword
if not db[name]["banned"]:
	clear()
	speed = int(float(db[name]["speed"]))
	writeinColor("Please wait while we start the game...",
	             color="blue",
	             attr=["bold"])
	slp(1)
	clear()
	write("In", addnewline=False)
	writeinColor("RAGNORAK",
	             color="red",
	             attr=['bold', 'dark'],
	             addnewline=False)
	write("you are a god. As dawn broke on 3/18/10243, a", addnewline=False)
	writeinColor("deadly horde of evolved monsters",
	             color="yellow",
	             addnewline=False)
	write(
	    "charged at the gods. All your comrades have died, and it seems that, in this lone world, you are",
	    addnewline=False)
	writeinColor("one of the " + str(len(db.keys())) + " survivors left",
	             color="yellow",
	             addnewline=False)
	write("in this world.")
	slp(1)
	speed = int(float(db[name]["speed"]))
	runMenu("mainMenu")
#main()
