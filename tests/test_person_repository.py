from lib.person_repository import PersonRepository
from lib.person import Person

def test_get_all_persons(db_connection):
    db_connection.seed("seeds/persons.sql")

    person_repo = PersonRepository(db_connection)

    persons = person_repo.all()

    assert persons == [
        Person(1, 'Learner One', 'email@email.com'),
        Person(2, 'Learner Two', 'email@email.com'),
        Person(3, 'Learner Three', 'email@email.com'),
        Person(4, 'Learner Four', 'email@email.com'),
        Person(5, 'Learner Five', 'email@email.com')
    ]

def test_get_one_person_from_database(db_connection):
    db_connection.seed("seeds/persons.sql")

    person_repo = PersonRepository(db_connection)

    person = person_repo.find(3)

    assert person.id == 3
    assert person.name == 'Learner Three'
    assert person.email == 'email@email.com'

def test_create_new_person(db_connection):
    db_connection.seed("seeds/persons.sql")

    person_repo = PersonRepository(db_connection)

    hunor = Person(None, 'Hunor', 'hunor@email.com')

    person_repo.create(hunor)

    persons = person_repo.all()

    assert persons == [
        Person(1, 'Learner One', 'email@email.com'),
        Person(2, 'Learner Two', 'email@email.com'),
        Person(3, 'Learner Three', 'email@email.com'),
        Person(4, 'Learner Four', 'email@email.com'),
        Person(5, 'Learner Five', 'email@email.com'),
        Person(6, 'Hunor', 'hunor@email.com')
    ]

