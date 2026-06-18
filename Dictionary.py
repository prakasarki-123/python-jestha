# dictionay: key value pair, {("key":"value"}

# car={
#     "brand":"Toyata",
#     "model":2026,
#     "color":"Red"
# }

# print(type(car))
# print(car)
# print(car["brand"]) access brand of car
# print(car["model"])

# print(car.get("color"))
# print(car.keys())
# print(car.values())
# print(car.items())

# print(car)
# car.update({"enginetype":"electric",
#             "abc":"345"})
# print(car)

# car.pop("model")
# car.popitem()

# print(car)
# car.clear()
# print(car)




# Loops in Dictionary
# car={
#     "brand":"Toyata",
#     "model":2026,
#     "color":"Red"
# }

# for i in car:
#     print(i)
#
# for i in car.keys():
#     print(i)

# for i in car.values():
#     print(i)


# for i in car.items():
#     print(i)

# for i,j in car.items():
#     print(i,j)



#Nested Dictionary
# cars={
#     "car1":{
#     "brand":"toyota",
#     "color":"Green"
#     },
#     "car2":{
#         "brand":"tesla",
#         "color":"Red",
#         "enginetype":"petrol"
#     }
# }
# print(cars)
#
# print(cars["car1"]["brand"])
# print(cars["car2"]["enginetype"])
