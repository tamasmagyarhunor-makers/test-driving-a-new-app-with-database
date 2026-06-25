from lib.person import Person

class PersonRepository():
    def __init__(self, conn):
        self.conn = conn
    
    def all(self):
        rows = self.conn.execute("SELECT * FROM persons")
        persons = []

        for db_row in rows:
            person = Person(db_row['id'], db_row['name'], db_row['email'])
            persons.append(person)

        return persons
    
    def find(self, person_id):
        rows = self.conn.execute("SELECT * FROM persons WHERE id = %s", [person_id])

        person = Person(rows[0]['id'], rows[0]['name'], rows[0]['email'])

        return person
    
    def create(self, person):
        self.conn.execute("INSERT INTO persons(name, email) VALUES(%s, %s)", [person.name, person.email])
