import time
def title():
    print('''Paris, one night in March. Four major jewels disappear from the Apollo Gallery of the Louvre: 
• the Queen's Necklace  
• the Imperial Diadem  
• the Bourbon Brooch  
• the Empress's Bracelet. 
A call from the museum gives you the mission of solving the case. ''')

def main():
    name_entered=input("Tape your detective name: ")
    while name_entered == "":
        name_entered=input("Tape your detective name: ")
    detective = {
        "name": name_entered,
        "chapter": 1,
        "score": 0,
        "identified_suspects": [],
        "found_clues": []
    }
    time.sleep(2)
    title()
    time.sleep(10)
    print("Welcome, Detective", name_entered,", now it's your turn to investigate !")
main()