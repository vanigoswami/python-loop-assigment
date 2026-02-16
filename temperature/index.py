# Name: Vani Goswami
# Roll No: IITP_AIMLH_2601041


print("Task 1 - Max and Min Temperature")

temps = [28, 32, 35, 29, 31, 27, 30]

highest_temp = temps[0]
lowest_temp = temps[0]

for value in temps:
    if value > highest_temp:
        highest_temp = value
    if value < lowest_temp:
        lowest_temp = value

print("Highest Temperature:", highest_temp)
print("Lowest Temperature:", lowest_temp)


print("\nTask 2 - Count Hot Days")

temps = [28, 32, 35, 29, 31, 27, 30]

count_hot = 0

for value in temps:
    if value <= 30:
        continue
    count_hot = count_hot + 1

print("Hot Days:", count_hot)


print("\nTask 3 - Temperature Alert")

temps = [28, 32, 35, 40, 31, 33, 30]

hot_count = 0
day_number = 1

for value in temps:
    if value >= 40:
        print("Hot Days before alert:", hot_count)
        print("Alert! Temperature reached", value, "on day", day_number)
        break

    if value > 30:
        hot_count = hot_count + 1

    day_number = day_number + 1
