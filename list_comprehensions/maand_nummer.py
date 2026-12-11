months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

result = [f"{number+1}: {month[:3].upper()}" for number, month in enumerate(months)]

print(result)