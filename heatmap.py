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
  
for i in range(row):
  for j in range(col):
    match (i,j):
      case _ if (i == 0 or i == 19) and (6 <= j <= 8):
                print("X", end=" ")
      case _ if ((i==10)):
        print("=", end=" ")
      case _ if ((1 <= i <= 4 or 15 <= i <= 18) and (j == 4 or j == 10)):
        print("|", end=" ")
      case _ if (i == 4 or i == 15) and (5 <= j <= 9):
        print("+", end=" ")
      case _ if (i == 0 or i == 19):
         print("_", end=" ")
      case _ if (j == 0 or j == 14):
         print("|", end=" ")
      case  ((2, 7) | (17, 7)):
         print("*", end=" ")
      case _:
         print(".", end=" ")
  print()

        
    
    
    
