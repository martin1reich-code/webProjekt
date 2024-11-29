DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Bike;
DROP TABLE IF EXISTS Rental;
DROP TABLE IF EXISTS Servis_Request;
DROP TABLE IF EXISTS Maintenance;
DROP TABLE IF EXISTS Review;
DROP TABLE IF EXISTS History;

CREATE TABLE User (
    ID_user INTEGER PRIMARY KEY AUTOINCREMENT,
    Username TEXT NOT NULL,
    Password TEXT NOT NULL,
    Role TEXT NOT NULL,
    Name TEXT NOT NULL,
    Surname TEXT NOT NULL,
    Email TEXT NOT NULL,
    Phone TEXT NOT NULL
);

CREATE TABLE Bike (
    ID_bike INTEGER PRIMARY KEY,
    Name TEXT NOT NULL,
    Year INTEGER NOT NULL,
    Description TEXT,
    Status TEXT NOT NULL,
    Image BLOB,
    Price INTEGER NOT NULL
);

CREATE TABLE Rental (
    ID_rental INTEGER PRIMARY KEY AUTOINCREMENT,
    StartDate DATE NOT NULL,
    EndDate DATE NOT NULL,
    PaymentMethod TEXT NOT NULL,
    Price REAL NOT NULL,
    ID_user INTEGER NOT NULL,
    ID_bike INTEGER NOT NULL,
    FOREIGN KEY (ID_user) REFERENCES User(ID_user),
    FOREIGN KEY (ID_bike) REFERENCES Bike(ID_bike)
);

CREATE TABLE Servis_Request (
    ID_servis INTEGER PRIMARY KEY AUTOINCREMENT,
    ProblemDescription TEXT NOT NULL,
    RequestDate DATE NOT NULL,
    ID_bike INTEGER NOT NULL,
    State text,
    FOREIGN KEY (ID_bike) REFERENCES Bike(ID_bike)
);

CREATE TABLE Maintenance (
    ID_maintenance INTEGER PRIMARY KEY AUTOINCREMENT,
    Description TEXT NOT NULL,
    State TEXT NOT NULL,
    Date DATE NOT NULL,
    ID_servis INTEGER NOT NULL,
    FOREIGN KEY (ID_servis) REFERENCES Servis_Request(ID_servis)
);

CREATE TABLE Review (
    ID_review INTEGER PRIMARY KEY AUTOINCREMENT,
    Customer_name TEXT NOT NULL,
    Description TEXT NOT NULL,
    ID_bike INTEGER NOT NULL,
    FOREIGN KEY (ID_bike) REFERENCES Bike(ID_bike)
);

CREATE TABLE History (
    ID_history INTEGER PRIMARY KEY,
    ConditionAtReturn TEXT NOT NULL,
    Comment TEXT,
    ID_rental INTEGER NOT NULL,
    FOREIGN KEY (ID_rental) REFERENCES Rental(ID_rental)
);
INSERT INTO User (ID_user, Username, Password, Role, Name, Surname, Email, Phone) VALUES
(1, 'john_doe', 'password123', 'customer', 'John', 'Doe', 'john.doe@example.com', '123456789'),
(2, 'jane_smith', 'securepassword', 'employee', 'Jane', 'Smith', 'jane.smith@example.com', '987654321');

INSERT INTO Bike (ID_bike, Name, Year, Description, Status, Image,Price) VALUES
(1, 'Mountain Explorer', 2020, 'Robustní horské kolo vhodné pro terénní jízdu.', 'Available', 'images/1.webp',1000),
(2, 'City Cruiser', 2019, 'Lehké městské kolo pro každodenní dopravu.', 'Available', 'images/2.webp',1500),
(3, 'Road Racer', 2021, 'Kolo navržené pro rychlou jízdu na silnici.', 'Rented', 'images/3.webp',1600),
(4, 'Hybrid Commuter', 2022, 'Univerzální kolo kombinující vlastnosti silničních a horských kol.', 'Available', 'images/4.webp',1000),
(5, 'Electric Dream', 2023, 'Moderní elektrické kolo pro snadnou a rychlou jízdu.', 'Under Maintenance', 'images/5.webp',1600),
(6, 'BMX Stunt', 2018, 'Kolo určené pro triky a akrobatické jízdy.', 'Available', 'images/6.webp',1200),
(7, 'Touring Companion', 2020, 'Spolehlivé kolo pro dlouhé výlety.', 'Available', 'images/7.webp',800),
(8, 'Kids Fun Bike', 2021, 'Bezpečné a snadno ovladatelné dětské kolo.', 'Available', 'images/8.webp',500);

--flask init-db