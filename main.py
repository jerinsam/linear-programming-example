from pulp import *

# Define Pronlem
model = LpProblem("Maximize_Profit", LpMaximize)

# Define Variables: consider x and y as the number of units of product A and B to be manufactured
x = LpVariable("x", 0, None)
y = LpVariable("y", 0, None)

# Define Objective Function: consider 10 and 20 as the profit (in dollars) per unit of product A and B
# Objective Function is the function that we want to maximize or minimize, in this case consider to maximize the profit
model += 40 * x + 30 * y, "Profit"

# Define Constraints: 
# consider 2 and 1 as the time required to produce one unit of product A and B
model += 2 * x + y <= 100, "Total Labor hours <= 100"

# 1* X  and 1* Y are the units needed to manufacture one unit of product A and B and 80 is the total materials
model += x + y <= 80, "Total Material <= 80"

# consider 0 as the minimum number of units of product A to be produced
model += x >= 0, "Number of units of product A >= 0"

# consider 0 as the minimum number of units of product B to be produced
model += y >= 0, "Number of units of product B >= 0"

# Solve the Problem
model.solve()

# Print the Results 
print("Status:", LpStatus[model.status])
print("x = ", value(x))
print("y = ", value(y))
print("Profit = ", value(model.objective))
