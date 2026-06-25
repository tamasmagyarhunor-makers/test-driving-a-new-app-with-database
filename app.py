from lib.database_connection import DatabaseConnection
from lib.artist_repository import ArtistRepository

from lib.person_repository import PersonRepository

# Connect to the database
connection = DatabaseConnection()
connection.connect()

# Seed with some seed data
connection.seed("seeds/music_library.sql")

# Retrieve all artists
artist_repository = ArtistRepository(connection)
artists = artist_repository.all()

# List them out
# for artist in artists:
#     print(artist)

connection.seed('seeds/persons.sql')
person_repo = PersonRepository(connection)

persons = person_repo.all()

for person in persons:
    print(person)
