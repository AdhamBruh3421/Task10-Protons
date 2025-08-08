
Treasure={
"clues" : ["beach","cave"],
"locations": {
    "beach": {
        "items": ["compass", "shovel"],
        "hint": "dig here"
},
    "cave": {
        "items": ["lantern", "gold coin"],
        "hint": "look behind rocks"
}
},
"crew" : ["First mate","Navigator"]
}

Treasure["crew"].append("Cook")

volcano ={ "volcano" : {
"items": ["diamond", "lava boots"],
"hint": "wear protection"
}}

Treasure["locations"].update(volcano)

Treasure["clues"].append("volcano")

Treasure["crew"].remove(Treasure["crew"][1])

for clue in Treasure["clues"]:
    for item in Treasure["locations"][clue]["items"]:
        if "gold coin" in item:
            print(f"Treasure! in {clue}")           
Treasurelen=len(Treasure["clues"])
for clue in Treasure["clues"]:
    print(clue,end=" : ")
    for item in Treasure["locations"][clue]["items"]:
        print(item, end=", ")
    print( )