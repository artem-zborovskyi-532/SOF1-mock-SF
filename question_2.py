LOCATIONS = {'Belgium': ['Zedelgem', 'Kontich', 'Roeselare'],
             'France': ['Valence', 'Paris'],
             'Italy': ['Florence', 'Milan']
                }

RESTAURANTS = {'Bar Bulot': ['Zedelgem', 1],
               'Enoteca Pinchiorri': ['Florence', 3],
               'Kei':['Paris', 3],
               'Fortuin': ['Kontich', 1 ],
               'Boury': ['Valence', 3],
               'La Voile': ['Valence', 2],
               'Contraste': ['Paris', 1],
               'Andrea Aprea':['Milan', 2],
               'Seta':['Milan', 2],
               'Boury B':['Roeselare', 3]}

def format_details(details:list) -> str:
   if len(details) != 3:
      raise ValueError("Invalid details.")
   
   name, location, rating = details
   rating_str = ""
   if rating == 1:
      rating_str = "* star"
   else:
      rating_str = "*" * rating + " stars"
   return f"{name} is located in {location} and has {rating_str}.\n"

def find_restaurants(country:str, stars:int) -> str:
   if stars > 3 or stars < 1:
      raise ValueError("Invalid number of Michelin Stars.")
   
   if country not in LOCATIONS:
      raise ValueError("Given country is not in the dictionary.")
   
   res = ""
   cities = LOCATIONS[country]

   for city in cities:
      for name, (location, rating) in RESTAURANTS.items():
         if rating == stars and location == city:
            res += format_details([name, location, rating])

   if res == "":
      rating_str = ""
      if stars == 1:
         rating_str = "* star"
      else:
         rating_str = "*" * stars + " stars"
      return f"There are no {rating_str} restaurants in {country}.\n"
   else: 
      return res