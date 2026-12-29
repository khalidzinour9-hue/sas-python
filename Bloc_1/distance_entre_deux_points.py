# Distance entre deux points
import math

x1 =float(input("entre x1 :")) 
y1 =float(input("entre y1:")) 
x2 =float(input("entre X2 :")) 
y2 = float(input("entre Y2 :")) 

dis = math.sqrt((x1 - x2)**2 + (y1 - y2)**2 )

print(f"distance : {dis:.2f}")
