class Person:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email
    
    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __repr__(self):
        return f"Person({self.id}, {self.name}, {self.email})"