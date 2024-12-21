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
    ID_bike INTEGER PRIMARY KEY AUTOINCREMENT,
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
    Status text not null,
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
(1, 'john_doe', 'heslo', 'customer', 'John', 'Doe', 'john.doe@example.com', '123456789'),
(2, 'jane_smith', 'heslo', 'employee', 'Jane', 'Smith', 'jane.smith@example.com', '987654321');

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
INSERT INTO Rental (StartDate, EndDate, PaymentMethod, Price, ID_user, ID_bike, Status)
VALUES
    ('2024-01-01', '2024-01-03', 'Credit Card', 700.00, 1, 2, 'ukončen'),
    ('2024-01-05', '2024-01-07', 'Cash', 400.00, 1, 3, 'ukončen'),
    ('2024-01-10', '2024-01-12', 'PayPal', 700.00, 1, 4, 'ukončen'),
    ('2024-02-01', '2024-02-05', 'Credit Card', 1000.00, 2, 5, 'ukončen'),
    ('2024-02-10', '2024-02-15', 'Cash', 1500.00, 1, 8, 'ukončen'),
    ('2024-03-01', '2024-03-03', 'Credit Card', 500.00, 1, 2, 'ukončen'),
    ('2024-03-05', '2024-03-08', 'PayPal', 600.00, 1, 3, 'ukončen'),
    ('2024-03-10', '2024-03-12', 'Cash', 450.00, 1, 4, 'ukončen'),
    ('2024-04-01', '2024-04-04', 'Credit Card', 1200.00, 1, 5, 'ukončen'),
    ('2024-04-10', '2024-04-13', 'PayPal', 900.00, 1, 1, 'ukončen');

INSERT INTO Servis_Request (ProblemDescription, RequestDate, ID_bike, State)
VALUES
    ('Brakes not working', '2024-01-01', 1, 'čekajíci'),
    ('Flat tire', '2024-01-03', 2, 'čekajíci'),
    ('Chain broken', '2024-01-05', 3, 'čekajíci'),
    ('Gears not shifting', '2024-01-07', 4, 'čekajíci'),
    ('Handlebar loose', '2024-01-10', 5, 'čekajíci');

INSERT INTO Maintenance (Description, State, Date, ID_servis)
VALUES
    ('Replaced brake pads', 'Completed', '2024-01-02', 1),
    ('Repaired tire puncture', 'Completed', '2024-01-04', 2),
    ('Replaced chain', 'In Progress', '2024-01-06', 3),
    ('Adjusted gear mechanism', 'Completed', '2024-01-08', 4),
    ('Tightened handlebar bolts', 'Pending', '2024-01-11', 5);