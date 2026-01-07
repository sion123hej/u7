# för att strukturera all typ av data
# för att kunna spara data
import os
os.system('cls')

# pupils = {}

# pupil = {
#     "name" : "David",
#     "grade" : 2,
#     "school" : "DGBY Nacka",
#     "name": "Ninja",
#     "grade": 3,
#     "school": "DBGY Nacka"

# }

# print(f"hans namn är: {pupil['name']}")
# print(pupil['grade'])

car = {
    "brand" : "Tesla",
    "modell" : "Cybertruck",
    "year" : "2024"

}

print(f"Märke: {car['brand']}, Modell: {car['modell']}" )



cars = [
    {"brand" : "Tesla", "modell" : "cybertruck", "year" : "2024"},
    {"brand" : "Audi", "modell" : "Rs6", "year" : "2021"},
    {"brand" : "BMW", "modell" : "M5", "year" : "2025"},

]

print("Bilar")
for x in cars :
    print(f"brand: {x['brand']}, Modell: {x['modell']}, year: {x['year']}")

new_car = {"brand" : "Porsche", "modell" : "911", "year" : "2015"}
cars.append(new_car)

cars.pop(1)

cars[0]["year"] = "2025"

print("Ny lista")
for x in cars:
    print(f"brand: {x['brand']}, Modell: {x['modell']}, year: {x['year']}")