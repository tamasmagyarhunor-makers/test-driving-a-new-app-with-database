from lib.person import Person

def test_person_instantiates():
    hunor = Person(13, 'Hunor', 'hunor@makers.tech')

    assert hunor.id == 13
    assert hunor.name == 'Hunor'
    assert hunor.email == 'hunor@makers.tech'

def test_two_persons_with_same_attributes_are_equal():
    hunor = Person(13, 'Hunor', 'hunor@makers.tech')
    hunor2 = Person(13, 'Hunor', 'hunor@makers.tech')

    assert hunor == hunor2

def test_person_instance_prints_nicely():
    hunor = Person(13, 'Hunor', 'hunor@makers.tech')

    assert str(hunor) == "Person(13, Hunor, hunor@makers.tech)"
