DROP TABLE IF EXISTS persons;
DROP SEQUENCE IF EXISTS persons_id_seq;

CREATE SEQUENCE IF NOT EXISTS persons_id_seq;
CREATE TABLE persons (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255)
);

-- Finally, we add any records that are needed for the tests to run
INSERT INTO persons (name, email) VALUES ('Learner One','email@email.com');
INSERT INTO persons (name, email) VALUES ('Learner Two','email@email.com');
INSERT INTO persons (name, email) VALUES ('Learner Three','email@email.com');
INSERT INTO persons (name, email) VALUES ('Learner Four','email@email.com');
INSERT INTO persons (name, email) VALUES ('Learner Five','email@email.com');
