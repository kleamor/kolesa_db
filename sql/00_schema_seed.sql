-- Kolesa.kz educational database. All people, listings and transactions below are fictional.
-- Run in a dedicated PostgreSQL database as its owner.
DROP SCHEMA IF EXISTS kolesa CASCADE;
CREATE SCHEMA kolesa;
SET search_path TO kolesa, public;

CREATE TABLE cities (
    city_id integer PRIMARY KEY,
    city_name varchar(80) NOT NULL UNIQUE,
    region_name varchar(80) NOT NULL
);
CREATE TABLE brands (
    brand_id integer PRIMARY KEY,
    brand_name varchar(80) NOT NULL UNIQUE
);
CREATE TABLE models (
    model_id integer PRIMARY KEY,
    brand_id integer NOT NULL REFERENCES brands(brand_id),
    model_name varchar(80) NOT NULL,
    UNIQUE (brand_id, model_name)
);
CREATE TABLE body_types (
    body_type_id integer PRIMARY KEY,
    body_type_name varchar(50) NOT NULL UNIQUE
);
CREATE TABLE fuel_types (
    fuel_type_id integer PRIMARY KEY,
    fuel_type_name varchar(50) NOT NULL UNIQUE
);
CREATE TABLE transmissions (
    transmission_id integer PRIMARY KEY,
    transmission_name varchar(50) NOT NULL UNIQUE
);
CREATE TABLE app_users (
    user_id integer PRIMARY KEY,
    display_name varchar(100) NOT NULL,
    email varchar(120) NOT NULL UNIQUE,
    home_city_id integer NOT NULL REFERENCES cities(city_id),
    account_type varchar(10) NOT NULL CHECK (account_type IN ('private','dealer')),
    registered_at date NOT NULL
);
CREATE TABLE vehicles (
    vehicle_id integer PRIMARY KEY,
    model_id integer NOT NULL REFERENCES models(model_id),
    body_type_id integer NOT NULL REFERENCES body_types(body_type_id),
    fuel_type_id integer NOT NULL REFERENCES fuel_types(fuel_type_id),
    transmission_id integer NOT NULL REFERENCES transmissions(transmission_id),
    manufacture_year integer NOT NULL CHECK (manufacture_year BETWEEN 1950 AND 2030),
    engine_liters numeric(3,1) NOT NULL CHECK (engine_liters > 0),
    mileage_km integer NOT NULL CHECK (mileage_km >= 0),
    color varchar(40) NOT NULL
);
CREATE TABLE listings (
    listing_id integer PRIMARY KEY,
    vehicle_id integer NOT NULL REFERENCES vehicles(vehicle_id),
    seller_id integer NOT NULL REFERENCES app_users(user_id),
    city_id integer NOT NULL REFERENCES cities(city_id),
    title varchar(160) NOT NULL,
    asking_price_kzt numeric(12,0) NOT NULL CHECK (asking_price_kzt > 0),
    posted_at date NOT NULL,
    status varchar(10) NOT NULL CHECK (status IN ('active','reserved','sold'))
);
CREATE TABLE listing_photos (
    photo_id integer PRIMARY KEY,
    listing_id integer NOT NULL REFERENCES listings(listing_id),
    photo_url varchar(200) NOT NULL UNIQUE,
    position_no integer NOT NULL CHECK (position_no > 0),
    UNIQUE (listing_id, position_no)
);
CREATE TABLE favorites (
    user_id integer NOT NULL REFERENCES app_users(user_id),
    listing_id integer NOT NULL REFERENCES listings(listing_id),
    saved_at date NOT NULL,
    PRIMARY KEY (user_id, listing_id)
);
CREATE TABLE inquiries (
    inquiry_id integer PRIMARY KEY,
    listing_id integer NOT NULL REFERENCES listings(listing_id),
    buyer_id integer NOT NULL REFERENCES app_users(user_id),
    inquiry_date date NOT NULL,
    message_text varchar(250) NOT NULL,
    status varchar(10) NOT NULL CHECK (status IN ('new','answered','closed'))
);
CREATE TABLE sales (
    sale_id integer PRIMARY KEY,
    listing_id integer NOT NULL UNIQUE REFERENCES listings(listing_id),
    buyer_id integer NOT NULL REFERENCES app_users(user_id),
    sold_at date NOT NULL,
    sale_price_kzt numeric(12,0) NOT NULL CHECK (sale_price_kzt > 0)
);

INSERT INTO cities VALUES
(1,'Almaty','Almaty'),(2,'Astana','Astana'),(3,'Shymkent','Shymkent'),
(4,'Karaganda','Karaganda'),(5,'Aktobe','Aktobe'),(6,'Kostanay','Kostanay');
INSERT INTO brands VALUES
(1,'Toyota'),(2,'Hyundai'),(3,'Kia'),(4,'Chevrolet'),(5,'Volkswagen');
INSERT INTO models VALUES
(1,1,'Camry'),(2,1,'Corolla'),(3,1,'RAV4'),(4,2,'Sonata'),
(5,2,'Tucson'),(6,2,'Elantra'),(7,3,'Sportage'),(8,3,'Rio'),
(9,4,'Cobalt'),(10,4,'Onix'),(11,5,'Polo'),(12,5,'Tiguan');
INSERT INTO body_types VALUES
(1,'Sedan'),(2,'Crossover'),(3,'Hatchback'),(4,'SUV');
INSERT INTO fuel_types VALUES
(1,'Petrol'),(2,'Diesel'),(3,'Hybrid'),(4,'Electric');
INSERT INTO transmissions VALUES
(1,'Automatic'),(2,'Manual'),(3,'CVT');
INSERT INTO app_users VALUES
(1,'Aida S.','aida@example.test',1,'private','2024-02-10'),
(2,'Murat T.','murat@example.test',2,'private','2024-04-03'),
(3,'Dana K.','dana@example.test',3,'private','2024-06-18'),
(4,'Arman B.','arman@example.test',4,'private','2025-01-12'),
(5,'South Auto Demo','southauto@example.test',1,'dealer','2023-09-01'),
(6,'Capital Motors Demo','capitalmotors@example.test',2,'dealer','2023-10-06'),
(7,'Zarina N.','zarina@example.test',5,'private','2025-02-20'),
(8,'Timur R.','timur@example.test',6,'private','2025-03-15');
INSERT INTO vehicles VALUES
(1,1,1,1,1,2018,2.5,91000,'Black'),
(2,2,1,1,3,2020,1.8,63000,'White'),
(3,3,2,3,3,2022,2.5,28000,'Silver'),
(4,4,1,1,1,2019,2.4,78000,'Blue'),
(5,5,2,2,1,2021,2.0,49000,'Gray'),
(6,6,1,1,2,2017,1.6,122000,'White'),
(7,7,2,1,1,2023,2.0,19000,'Red'),
(8,8,1,1,1,2018,1.6,97000,'Silver'),
(9,9,1,1,2,2021,1.5,45000,'White'),
(10,10,1,1,1,2024,1.2,8000,'Blue'),
(11,11,1,1,2,2016,1.6,135000,'Gray'),
(12,12,4,2,1,2020,2.0,68000,'Black'),
(13,1,1,1,1,2020,2.5,62000,'White'),
(14,3,2,3,3,2019,2.5,86000,'Green'),
(15,4,1,1,1,2022,2.5,33000,'Black'),
(16,7,2,1,1,2020,2.0,71000,'White'),
(17,9,1,1,2,2023,1.5,25000,'Silver'),
(18,5,2,2,1,2018,2.0,110000,'Blue');
INSERT INTO listings VALUES
(1,1,1,1,'Toyota Camry 2018',10500000,'2026-09-01','active'),
(2,2,2,2,'Toyota Corolla 2020',8200000,'2026-09-03','active'),
(3,3,5,1,'Toyota RAV4 Hybrid 2022',18200000,'2026-09-05','reserved'),
(4,4,3,3,'Hyundai Sonata 2019',9300000,'2026-09-06','active'),
(5,5,6,2,'Hyundai Tucson Diesel 2021',13900000,'2026-09-08','active'),
(6,6,4,4,'Hyundai Elantra 2017',6100000,'2026-09-10','sold'),
(7,7,5,1,'Kia Sportage 2023',16200000,'2026-09-12','active'),
(8,8,7,5,'Kia Rio 2018',6700000,'2026-09-15','sold'),
(9,9,6,2,'Chevrolet Cobalt 2021',6200000,'2026-09-18','active'),
(10,10,5,1,'Chevrolet Onix 2024',9100000,'2026-09-20','active'),
(11,11,8,6,'Volkswagen Polo 2016',5200000,'2026-09-22','sold'),
(12,12,6,2,'Volkswagen Tiguan 2020',15700000,'2026-09-25','active'),
(13,13,5,1,'Toyota Camry 2020',13400000,'2026-10-01','active'),
(14,14,2,2,'Toyota RAV4 2019',14600000,'2026-10-03','sold'),
(15,15,6,2,'Hyundai Sonata 2022',12800000,'2026-10-06','active'),
(16,16,3,3,'Kia Sportage 2020',11100000,'2026-10-08','sold'),
(17,17,5,1,'Chevrolet Cobalt 2023',7600000,'2026-10-10','active'),
(18,18,7,5,'Hyundai Tucson 2018',8500000,'2026-10-12','sold');
INSERT INTO listing_photos VALUES
(1,1,'https://example.test/photo/1.jpg',1),(2,2,'https://example.test/photo/2.jpg',1),
(3,3,'https://example.test/photo/3.jpg',1),(4,4,'https://example.test/photo/4.jpg',1),
(5,5,'https://example.test/photo/5.jpg',1),(6,6,'https://example.test/photo/6.jpg',1),
(7,7,'https://example.test/photo/7.jpg',1),(8,8,'https://example.test/photo/8.jpg',1),
(9,9,'https://example.test/photo/9.jpg',1),(10,10,'https://example.test/photo/10.jpg',1),
(11,11,'https://example.test/photo/11.jpg',1),(12,12,'https://example.test/photo/12.jpg',1),
(13,13,'https://example.test/photo/13.jpg',1),(14,14,'https://example.test/photo/14.jpg',1),
(15,15,'https://example.test/photo/15.jpg',1),(16,16,'https://example.test/photo/16.jpg',1),
(17,17,'https://example.test/photo/17.jpg',1),(18,18,'https://example.test/photo/18.jpg',1);
INSERT INTO favorites VALUES
(2,1,'2026-09-04'),(3,1,'2026-09-07'),(1,3,'2026-09-08'),
(4,3,'2026-09-09'),(7,5,'2026-09-11'),(8,7,'2026-09-14'),
(1,9,'2026-09-19'),(2,10,'2026-09-21'),(3,12,'2026-09-27'),
(4,13,'2026-10-02'),(7,15,'2026-10-07'),(8,17,'2026-10-11');
INSERT INTO inquiries VALUES
(1,1,2,'2026-09-04','Is the car available?','answered'),
(2,2,3,'2026-09-05','Can I inspect it?','answered'),
(3,3,4,'2026-09-09','Is there a service history?','new'),
(4,4,1,'2026-09-10','Is the price negotiable?','answered'),
(5,5,7,'2026-09-12','Any accident history?','new'),
(6,6,8,'2026-09-13','Can I test drive?','closed'),
(7,7,2,'2026-09-15','Is delivery possible?','answered'),
(8,8,3,'2026-09-17','Is it still listed?','closed'),
(9,9,1,'2026-09-20','Can you share details?','new'),
(10,12,4,'2026-09-28','How many owners?','answered'),
(11,15,7,'2026-10-08','Does it have warranty?','new'),
(12,17,8,'2026-10-12','Can we meet tomorrow?','answered');
INSERT INTO sales VALUES
(1,6,8,'2026-09-16',5900000),
(2,8,3,'2026-09-20',6500000),
(3,11,1,'2026-09-27',5000000),
(4,14,4,'2026-10-07',14100000),
(5,16,2,'2026-10-12',10800000),
(6,18,3,'2026-10-18',8100000);
