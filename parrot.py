class parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
nature=parrot("mikiee",2) 
print("parrot is a ",nature.species,"the name of my parrot is ", nature.name,"The age of my parrot is ",nature.age)       
nature1=parrot("mishi",5) 
print("parrot is a ",nature1.species,"the name of my parrot is ", nature1.name,"The age of my parrot is ",nature1.age)    