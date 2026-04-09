# Day 2: Interactive Costing Tools

print ("--- QS Project Calculator ---")

project_name =input("Enter Project Name: ")

total_cost = float(input("Enter Project Cost (£): "))
area_sqm = float(input("Enter the total area (sqm): "))

cost_per_unit = total_cost/area_sqm

print (f"\n Summary for the Project: {project_name}")
print (f"The Cost per square meter is: £ {cost_per_unit:.2f}")
if cost_per_unit > 200:
    print("WARNING: This project is OVER BUDGET!")

else:
    print("Project is within budget.")
































'''# Day 1: Basic Variables and Output
project_name = "Warehouse Alpha"
total_cost = 600000
area_sqm = 3000

# Calculate cost per sqm
cost_per_unit = total_cost / area_sqm

print(f"Project: {project_name}")
print(f"The cost per square meter is: £{cost_per_unit}")'''