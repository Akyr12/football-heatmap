import random

def get_squares_in_zone(field, target_zone):
    squares = []
    for i in range(20):
        for j in range(15):
            if field[i][j] == target_zone:
                squares.append((i, j))
    return squares

row=20
col=15
field=[]
left_wing=0
left_halfspace=1
centre=2
right_halfspace=3
right_wing=4
attacking_third=0  
middle_third=1
defensive_third=2
def zones_thirds(i):
  if i <= 6:
        return  attacking_third  
  elif i <= 12:
        return  middle_third  
  else:
        return defensive_third
def zones_lanes(j):
    return j // 3
  
for i in range(row):
  rows=[]
  for j in range(col):
    rows.append((zones_thirds(i),zones_lanes(j)))
  field.append(rows)
    
class player:
  def __init__(self,name,position,preferred_foot,weak_foot,traits):
    self.name =name
    self.position =position
    self.prefered_foot= preferred_foot
    self.weak_foot=weak_foot
    self.traits=traits

TRAIT_ZONES = {
    "box_to_box": [
        (defensive_third, centre),
        (middle_third, centre),
        (attacking_third, centre)
    ],
    "box_to_box_lm": [
        (defensive_third, left_wing),
        (middle_third, left_wing),
        (middle_third, left_halfspace),
        (attacking_third, left_wing)
    ],
    "box_to_box_rm": [
        (defensive_third, right_wing),
        (middle_third, right_wing),
        (middle_third, right_halfspace),
        (attacking_third, right_wing),
        (attacking_third, centre)
    ],
    "poacher": [
        (attacking_third, centre)
    ],
    "target_man": [
        (middle_third, centre),
        (attacking_third, centre)
    ],
    "false_9": [
        (middle_third, centre),
        (attacking_third, centre),
        (attacking_third, left_halfspace),
        (attacking_third, right_halfspace)
    ],
    "inverted_lw": [
        (middle_third, left_wing),
        (attacking_third, left_wing),
        (attacking_third, left_halfspace),
        (attacking_third, centre)
    ],
    "inverted_rw": [
        (middle_third, right_wing),
        (attacking_third, right_wing),
        (attacking_third, right_halfspace),
        (attacking_third, centre)
    ],
    "whipped_crosser": [
        (middle_third, left_wing),
        (attacking_third, left_wing),
        (middle_third, right_wing),
        (attacking_third, right_wing)
    ],
    "power_header": [
        (defensive_third, centre),
        (attacking_third, centre)
    ],
    "defensive_anchor": [
        (defensive_third, centre),
        (defensive_third, left_halfspace),
        (defensive_third, right_halfspace),
        (middle_third, centre)
    ],
    "ball_playing_cb": [
        (defensive_third, centre),
        (defensive_third, left_halfspace),
        (defensive_third, right_halfspace),
        (middle_third, left_halfspace),
        (middle_third, right_halfspace)
    ],
    "mezzala": [
        (middle_third, left_halfspace),
        (middle_third, right_halfspace),
        (attacking_third, left_halfspace),
        (attacking_third, right_halfspace)
    ],
    "tactician": [
        (middle_third, left_wing),
        (middle_third, left_halfspace),
        (middle_third, centre),
        (middle_third, right_halfspace),
        (middle_third, right_wing)
    ],
    "fullback_lb": [
        (defensive_third, left_wing),
        (middle_third, left_wing),
        (attacking_third, left_wing)
    ],
    "fullback_rb": [
        (defensive_third, right_wing),
        (middle_third, right_wing),
        (attacking_third, right_wing)
    ],
    "sweeper_keeper": [
        (defensive_third, centre),
        (middle_third, centre)
    ]
}
POSITION_ZONES = {
    "GK": [
        (defensive_third, centre)
    ],
    "CB": [
        (defensive_third, centre),
        (defensive_third, left_halfspace),
        (defensive_third, right_halfspace)
    ],
    "LB": [
        (defensive_third, left_wing),
        (middle_third, left_wing)
    ],
    "RB": [
        (defensive_third, right_wing),
        (middle_third, right_wing)
    ],
    "CDM": [
        (defensive_third, centre),
        (middle_third, centre)
    ],
    "CM": [
        (middle_third, centre),
        (middle_third, left_halfspace),
        (middle_third, right_halfspace)
    ],
    "CAM": [
        (middle_third, centre),
        (attacking_third, centre)
    ],
    "LM": [
        (middle_third, left_wing),
        (middle_third, left_halfspace),
        (middle_third, centre)
    ],
    "RM": [
        (middle_third, right_wing),
        (middle_third, right_halfspace),
        (middle_third, centre)
    ],
    "LW": [
        (middle_third, left_wing),
        (middle_third, left_halfspace),
        (middle_third, centre),
        (attacking_third, left_wing),
        (attacking_third, left_halfspace),
        (attacking_third, centre)
    ],
    "RW": [
        (middle_third, right_wing),
        (middle_third, right_halfspace),
        (middle_third, centre),
        (attacking_third, right_wing),
        (attacking_third, right_halfspace),
        (attacking_third, centre)
    ],
    "ST": [
        (middle_third, centre),
        (attacking_third, centre)
    ]
}
def drifts_to_centre(player):
    if player.weak_foot < 4:
        return True
    else:
        return False
def generate_heatmap(player, field, touches=55):
    heatmap = []
    for i in range(20):
        row = []
        for j in range(15):
            row.append(0)
        heatmap.append(row)

    trait_zone_pool = []
    for trait in player.traits:
        trait_zone_pool.extend(TRAIT_ZONES[trait])

    for _ in range(touches):
        if random.random() < 0.6 or len(trait_zone_pool) == 0:
            chosen_zone = random.choice(POSITION_ZONES[player.position])
        else:
            chosen_zone = random.choice(trait_zone_pool)

        if drifts_to_centre(player) and random.random() < 0.3:
            third, lane = chosen_zone
            chosen_zone = (third, centre)

        squares = get_squares_in_zone(field, chosen_zone)
        i, j = random.choice(squares)
        heatmap[i][j] += 1

    return heatmap
def print_heatmap(hm):
    for i in range(row):
        for j in range(col):
            if hm[i][j] >= 3:
                print("@", end=" ")
            elif hm[i][j] == 2:
                print("#", end=" ")
            elif hm[i][j] == 1:
                print("#", end=" ")
            else:
                match (i, j):
                    case _ if (i == 0 or i == 19) and (6 <= j <= 8):
                        print("X", end=" ")
                    case _ if (i == 10):
                        print("=", end=" ")
                    case _ if ((1 <= i <= 4 or 15 <= i <= 18) and (j == 4 or j == 10)):
                        print("|", end=" ")
                    case _ if (i == 4 or i == 15) and (5 <= j <= 9):
                        print("+", end=" ")
                    case _ if (i == 0 or i == 19):
                        print("_", end=" ")
                    case _ if (j == 0 or j == 14):
                        print("|", end=" ")
                    case ((2, 7) | (17, 7)):
                        print("*", end=" ")
                    case _:
                        print(".", end=" ")
        print()
def create_player_from_input():
    print("\n--- Create a Player ---")
    print("Positions:", ", ".join(POSITION_ZONES.keys()))
    print("Traits:", ", ".join(TRAIT_ZONES.keys()))
    print()

    name = input("Player name: ").strip()

    position = input("Position: ").strip().upper()
    while position not in POSITION_ZONES:
        print("Invalid position. Pick from:", ", ".join(POSITION_ZONES.keys()))
        position = input("Position: ").strip().upper()

    preferred_foot = input("Preferred foot (left/right): ").strip().lower()
    weak_foot = int(input("Weak foot rating (1-5): "))

    raw_traits = input("Traits (comma-separated, or press Enter for none): ").strip()
    traits = []
    if raw_traits != "":
        for item in raw_traits.split(","):
            clean_trait = item.strip().lower()
            if clean_trait in TRAIT_ZONES:
                traits.append(clean_trait)
            else:
                print(f"Skipping unknown trait: '{clean_trait}'")

    return player(name, position, preferred_foot, weak_foot, traits)



while True:
    p = create_player_from_input()
    hm = generate_heatmap(p, field)
    print(f"\n--- {p.name} ({p.position} | WF: {p.weak_foot} | Traits: {p.traits}) ---")
    print_heatmap(hm)

    again = input("\nTest another player? (y/n): ").strip().lower()
    if again != "y":
        break

        
    
    
    
