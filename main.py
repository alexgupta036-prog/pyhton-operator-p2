print("Smart school day planer")
print("Answer 3 quick questions and I will plan your day!")
day = input("What day is it?").strip().capitalize()
weather = input("Is it sunnny/rainy or cloudy").strip().lower()
homework = input("Is your homework done?").strip().lower()
print()
print(f"Your plan for {day}")
print("-"*35)
if day == "Saturday" or day == "Sunday":
    print("Day type: Weekend Enjoy your free time")
elif day == "Monday":
    print("Day type: First day of the week Pack your weekly planer")
elif day in ("Tuesday", "Wednesday", "Thursday"):
    print("Day type: Regular School Day stay foucused")
elif day == "Friday":
    print("Day type: Last school day return books to library")
else:
    print("Day type: Day not recognized plz check your spelling")

if weather == "sunny" and homework == "yes":
    print("After school: head to park great weather and homework is done ")
if weather == "rainy" or weather == "cloudy":
    print("Weather tip: pack your umbrella it may get wet outside")
if not (homework == "yes"):
    print("homework: not done yet finnish it before going outside")
if weather == "rainy" and not (homework == "yes"):
    print("Best plan: Stay in finnish homework and watch your favorite show")
elif weather == "sunny" and homework == "yes" and not (day == "Saturday" or day == "Sunday"):
    print("Best plan: all set for a great school day. You are prepared ")
elif (day == "Saturady" or day == "Sunday") and weather == "sunny":
    print("Best plan: Perfect weekend weather hed outside and have fun!")
else:
    print("Best plan: Take it one step at a time")
print()
print("Plan complete have a wonderful day!")