#Check Season Monsoon, Summer, Winter using switch Case

season = input("Enter season (monsoon/summer/winter):")

match season.lower():
    
    case "monsoon":
        print("Rainy season")

    case "summer":
        print("Hot season")
    
    case "winter":
        print("Cold season")
        
    case _:
        print("invalid season")    