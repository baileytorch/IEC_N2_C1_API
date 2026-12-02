CREATE TABLE geos(
  id INTEGER AUTO_INCREMENT,
  lat DECIMAL(7,4) NOT NULL,
  lng DECIMAL(7,4) NOT NULL,

  CONSTRAINT pk_geos PRIMARY KEY (id)
) COMMENT = 'Datos de geolocalizaciones (GEOS - GEO)de direcciones (ADDRESSES - ADDRESS) de JsonPlaceholder';

CREATE TABLE addresses(
  id INTEGER AUTO_INCREMENT,
  street VARCHAR(50) NOT NULL,
  suite VARCHAR(20) NOT NULL,
  city VARCHAR(50) NOT NULL,
  zipcode VARCHAR(20) NOT NULL,
  geo INTEGER NOT NULL,

  CONSTRAINT pk_addresses PRIMARY KEY (id),
  CONSTRAINT fk_addresses_geos FOREIGN KEY (geo) REFERENCES geos(id)
) COMMENT = 'Datos de direcciones (ADDRESSES - ADDRESS) de usuarios (USERS) de JsonPlaceholder';

CREATE TABLE companies(
  id INTEGER AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  catchPhrase TEXT NOT NULL,
  bs VARCHAR(255) NOT NULL,

  CONSTRAINT pk_companies PRIMARY KEY (id)
) COMMENT = 'Datos de compañías (COMPANY - COMPANIES) donde trabajan usuarios (USERS) de JsonPlaceholder';

CREATE TABLE users(
  id INTEGER AUTO_INCREMENT,
  name VARCHAR(50) NOT NULL,
  username VARCHAR(25) NOT NULL,
  email VARCHAR(255) NOT NULL,
  address INTEGER NOT NULL,
  phone VARCHAR(15) NOT NULL,
  website VARCHAR(255) NOT NULL,
  company INTEGER NOT NULL,

  CONSTRAINT pk_users PRIMARY KEY (id),
  CONSTRAINT fk_users_addresses FOREIGN KEY (address) REFERENCES addresses(id),
  CONSTRAINT fk_users_companies FOREIGN KEY (company) REFERENCES companies(id)
) COMMENT = 'Datos de usuarios (USERS) de JsonPlaceholder';

-- Generar el resto de la estructura...

CREATE TABLE posts(
  id INTEGER AUTO_INCREMENT

  CONSTRAINT pk_posts PRIMARY KEY (id)
) COMMENT = 'Datos de publicaciones (POSTS - POST) de usuarios (USERS) de JsonPlaceholder';

CREATE TABLE comments(
  id INTEGER AUTO_INCREMENT

  CONSTRAINT pk_comments PRIMARY KEY (id)
) COMMENT = 'Datos de comentarios (COMMENTS - COMMENT) de publicaciones (POSTS - POST) de JsonPlaceholder';

CREATE TABLE albums(
  id INTEGER AUTO_INCREMENT

  CONSTRAINT pk_albums PRIMARY KEY (id)
) COMMENT = 'Datos de albumes (ALBUMS - ALBUM) de fotos (PHOTOS) de JsonPlaceholder';

CREATE TABLE photos(
  id INTEGER AUTO_INCREMENT

  CONSTRAINT pk_photos PRIMARY KEY (id)
) COMMENT = 'Datos de fotos (PHOTOS) que pertenecen a álbumes (ALBUMS - ALBUM) de JsonPlaceholder';

CREATE TABLE todos(
  id INTEGER AUTO_INCREMENT

  CONSTRAINT pk_todos PRIMARY KEY (id)
) COMMENT = 'Datos de albumes (ALBUMS - ALBUM) de fotos (PHOTOS) de JsonPlaceholder';