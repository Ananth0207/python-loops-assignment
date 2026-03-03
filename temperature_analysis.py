# Name: Anantharaj Nagaraj
# Roll Number: 2602530
# Assignment: Python Loops & Automation - Subjective Question

print("===== Task 1: Find Maximum and Minimum =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
highest = temperatures[0]
lowest = temperatures[0]

for temp in temperatures:
    if temp > highest:
        highest = temp
    if temp < lowest:
        lowest = temp

print("Highest Temperature:", highest, "°C")
print("Lowest Temperature:", lowest, "°C")



print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]
count = 0
for i in temperatures:
   if(i > 30):
      count = count + 1
      continue

print (f"Hot Days (>30°C): {count}")


print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]

day = 0
count = 0

for i in temperatures:
    day = day + 1
    if i >= 40:
        break
    if i > 30:
        count = count + 1
    
print (f"Hot Days before alert: {count}")
print (f"Alert! Extreme temperature 40°C detected on Day {day}")


      


         


