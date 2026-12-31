country = "Pakistan"
# if country == "Pakistan":
#     print("PK")
# elif country == "India":
#     print("IN")
# elif country == "Egypt":
#     print("EG")
# elif country == "United States":
#     print("US")
# else:
#     print("Unknown Country.")

# CAN BE USED ONLY FOR MATCHING VALUES.
match country:
    case "Pakistan":
        print("PK")
    case "India":
        print("IN")
    case "Egypt":
        print("EG")
    case "United States":
        print("US")
    case _:
        print("Unknown Country.")