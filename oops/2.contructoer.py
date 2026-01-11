class Aquarium:
    base_fishes= ["pirana" ,"gold fish" ,"sting ray" ,"bubble fish"]
    def __init__(self , water , has_whale :bool):
        self.water = water;
        self.blue-whale = has_whale
    def get_all_fishes(self):
        print(self)
        return [i for i in self.base_fishes]
    
    def add_fish(self, name:str):
        self.base_fishes.append(name)

    def info(self):
        return f"my aquarium has {self.water} and the whale status is {self.blue-whale}"

fish = Aquarium(water="fresh water" ,has_whale=True)
print(fish.get_all_fishes())
print(fish.add_fish("hugging fish"))
print(fish.get_all_fishes())