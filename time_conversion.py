minutes = float (input("how many minutes would you like to convert to hours? "))
hours = minutes / 60
print(f"{minutes} minutes is equal to {hours} hours.")
hours = minutes // 60
print(f"{minutes} minutes is equal to {hours} hours (using floor division).")
mins = minutes % 60
print(f"{minutes} minutes is equal to {hours} hours and {mins} minutes.")