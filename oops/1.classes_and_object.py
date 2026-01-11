class Aquarium:
    base_fishes= ["pirana" ,"gold fish" ,"sting ray" ,"bubble fish"]

    def get_all_fishes(self):
        print(self)
        return [i for i in self.base_fishes]
    
    def add_fish(self, name:str):
        self.base_fishes.append(name)


fish = Aquarium()
print(fish.get_all_fishes())
print(fish.add_fish("hugging fish"))
print(fish.get_all_fishes())