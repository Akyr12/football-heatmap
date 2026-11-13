row=20
col=15
field=[]
for i in range(row):
  rows=[]
  for j in range(col):
    rows.append(0)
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
