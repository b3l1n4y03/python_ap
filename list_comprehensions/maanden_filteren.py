months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

short_months = [month for month in months if len(month) <= 5]
result = [f"{number+1}: {month[:3].upper()}" for number, month in enumerate(short_months)]

print(result)