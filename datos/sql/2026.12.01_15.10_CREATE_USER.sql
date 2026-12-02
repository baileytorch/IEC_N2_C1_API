USE iec_n2_c1_api;

CREATE USER 'iec_n2_c1_api'@'localhost' IDENTIFIED BY 'iecn2c1api';

GRANT ALL PRIVILEGES ON iec_n2_c1_api.* TO 'iec_n2_c1_api'@'localhost';

FLUSH PRIVILEGES;