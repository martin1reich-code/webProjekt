DROP TABLE IF EXISTS User;
DROP TABLE IF EXISTS Bike;
DROP TABLE IF EXISTS Rental;
DROP TABLE IF EXISTS Servis_Request;
DROP TABLE IF EXISTS Maintenance;
DROP TABLE IF EXISTS Review;
DROP TABLE IF EXISTS History;

CREATE TABLE User (
    ID_user INTEGER PRIMARY KEY,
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
    Image BLOB
);

CREATE TABLE Rental (
    ID_rental INTEGER PRIMARY KEY,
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
    ID_servis INTEGER PRIMARY KEY,
    ProblemDescription TEXT NOT NULL,
    RequestDate DATE NOT NULL,
    ID_bike INTEGER NOT NULL,
    FOREIGN KEY (ID_bike) REFERENCES Bike(ID_bike)
);

CREATE TABLE Maintenance (
    ID_maintenance INTEGER PRIMARY KEY,
    Description TEXT NOT NULL,
    Date DATE NOT NULL,
    ID_servis INTEGER NOT NULL,
    FOREIGN KEY (ID_servis) REFERENCES Servis_Request(ID_servis)
);

CREATE TABLE Review (
    ID_review INTEGER PRIMARY KEY,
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

