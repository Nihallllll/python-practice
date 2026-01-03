class CustomModel:
    def __init__(self, name):  # Called when object is created
        self.name = name
    
    def __str__(self):  # Called by print() and str()
        return f"Model: {self.name}"
    
    def __repr__(self):  # Called in REPL, for debugging
        return f"CustomModel(name={self.name!r})"
    
    def __call__(self, x):  # Makes object callable like a function
        return f"Processing {x}"
    
    def __len__(self):  # Called by len()
        return len(self.name)
    
    def __getitem__(self, key):  # Allows indexing: obj[key]
        return self.name[key]
    
    def __enter__(self):  # Context manager start (with statement)
        print("Entering context")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):  # Context manager end
        print("Exiting context")
        return False

# Usage
model = CustomModel("GPT-4")
print(model)  # Uses __str__
print(len(model))  # Uses __len__
print(model(0))  # Uses __call__
print(model[4])  # Uses __getitem__

with model:  # Uses __enter__ and __exit__
    print("Inside context")
