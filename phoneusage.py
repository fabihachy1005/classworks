import matplotlib.pyplot as plt
import csv

ages = []
hours = []

with open("phone_usage.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:
        age = int(row["Age"])
        phone_hours = float(row["PhoneHours"])

        ages.append(age)
        hours.append(phone_hours)

plt.plot(ages, hours, marker='o')

plt.xlabel("Age")
plt.ylabel("Phone Usage (Hours)")
plt.title("Phone Usage by Age")

plt.grid()
plt.show()