print("Welcome to the interactive Personal Data Collector")


name=input("Please enter your name: ")
age=int(input("Please enter your Age: "))
Height_meters =float(input("Please enter your Height in meters : "))
favourite_number=int(input("Please enter your favourite number: "))


print("Thank you! Here is the information we collected: ")

print("name: ", name, "Type:", type(name),"Memory address: ", id(name))
print("age: ", age, "Type:", type (age), "Memory address; ", id(age))
print("Height: ", Height_meters, "Type:",type(Height_meters), "Memory address: ", id(Height_meters))
print("number: ",favourite_number, "Type: ",type(favourite_number), "Memory address: ", id(favourite_number))

current_year = 2026
birth_year = current_year - int(age)

print("Your birth year is approximately: ", birth_year, "(based on your age of", age,")")

print("Thank you for using the Personal Data Collector.Goodbye!")