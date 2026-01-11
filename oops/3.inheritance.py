class Sport:
    base_sport = "Cricket"
    def __init__(self, sport1, sport2, sport3):
        self.sport1 = sport1
        self.sport2 = sport2
        self.sport3 = sport3

    def country(self, name):
        self.country = name
        return self.country  # Return the value

    def national_sport(self, name=None):
        if name is None:
            name = Sport.base_sport
        self.national_sport_name = name
        return self.national_sport_name  # Return the value

class India(Sport):
    # Child constructor with additional parameters
    def __init__(self, sport1, sport2, sport3, population=None, capital=None):
        # Call parent constructor first
        super().__init__(sport1, sport2, sport3)
        # Initialize child-specific attributes
        self.population = population
        self.capital = capital
    
    def country(self, name):
        return super().country(name)
    
# Example 1: Basic usage
a = India("hockey", "football", "kabaddi")
print(a.national_sport())  # Now returns "Cricket"
print(a.country("india"))  # Now returns "india"
print(a.sport1)
print(a.sport2)
print(a.sport3)

print("\n--- Example 2: With child-specific parameters ---")
# Example 2: Using child constructor's additional parameters
b = India("hockey", "football", "kabaddi", population="1.4 billion", capital="New Delhi")
print(f"National sport: {b.national_sport()}")
print(f"Country: {b.country('India')}")
print(f"Sport 1: {b.sport1}")
print(f"Population: {b.population}")
print(f"Capital: {b.capital}")