CREATE TABLE authors(id serial PRIMARY KEY, name varchar(100) UNIQUE NOT NULL);
CREATE TABLE genres(id serial PRIMARY KEY, name varchar(50) UNIQUE NOT NULL);
CREATE TABLE users(id serial PRIMARY KEY, email varchar(254) UNIQUE NOT NULL);
CREATE TABLE profiles(user_id integer PRIMARY KEY REFERENCES users ON DELETE CASCADE, display_name varchar(100) NOT NULL);
CREATE TABLE books(
 id serial PRIMARY KEY, title varchar(160) NOT NULL,
 author_id integer NOT NULL REFERENCES authors ON DELETE RESTRICT,
 isbn varchar(13) UNIQUE NOT NULL CHECK(isbn ~ '^([0-9]{10}|[0-9]{13})$'),
 year integer NOT NULL, edition_year integer NOT NULL CHECK(year>0 AND edition_year>=year),
 copies integer NOT NULL CHECK(copies BETWEEN 1 AND 500),
 rating double precision NOT NULL CHECK(rating BETWEEN 0 AND 5));
CREATE TABLE book_genres(
 book_id integer REFERENCES books ON DELETE CASCADE,
 genre_id integer REFERENCES genres ON DELETE RESTRICT, PRIMARY KEY(book_id,genre_id));
CREATE TABLE loans(
 id serial PRIMARY KEY, book_id integer NOT NULL REFERENCES books ON DELETE RESTRICT,
 user_id integer NOT NULL REFERENCES users ON DELETE RESTRICT,
 issued date NOT NULL, due date NOT NULL CHECK(due>=issued),
 returned date CHECK(returned IS NULL OR returned>=issued));
CREATE INDEX ix_book_return ON loans(book_id,returned);
CREATE INDEX ix_author_year ON books(author_id,year);
