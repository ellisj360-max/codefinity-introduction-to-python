# Lists
meat=["Ham",3.99, 50,"Sliced"];
cheese=["Cheddar",5.49,100,"Sharp"];
condiment=["Mustard",1.99,75,"Spicy"];
deli_dept=[meat, cheese, condiment,];
print ("Initial Deli List:",deli_dept)


# print(deli_depot)
print("Ham" in deli_dept[0]) 
if deli_dept[0][2]<100:
     print ("Need reorder for "+ deli_dept[0][0])
     deli_dept[0][2]=100
else:
    print ("No re-order required for "+ deli_dept[0][0] +" current quantity is"), print(deli_dept [0][2] )
#add a seasonal meat
seasonal_meat=["Turkey",4.50, 100, "sliced"]
deli_dept.append (seasonal_meat)
deli_dept.remove (condiment)

deli_dept.sort()
print ("Updated Deli List:", deli_dept)