-- Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
);

-- Donors table
CREATE TABLE donors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    blood_group TEXT,
    health_status TEXT,
    approved BOOLEAN DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Donations table
CREATE TABLE donations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    donor_id INTEGER,
    quantity_ml INTEGER NOT NULL,
    donation_date DATE,
    status TEXT,
    FOREIGN KEY (donor_id) REFERENCES donors(id)
);

-- Milk inventory table
CREATE TABLE milk_batches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    batch_code TEXT UNIQUE,
    quantity_ml INTEGER NOT NULL,
    pasteurized BOOLEAN DEFAULT 0,
    expiry_date DATE,
    available BOOLEAN DEFAULT 1
);

-- Milk requests table
CREATE TABLE milk_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital_name TEXT NOT NULL,
    quantity_ml INTEGER NOT NULL,
    request_date DATETIME,
    status TEXT
);

-- Reports table
CREATE TABLE reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_type TEXT,
    generated_date DATETIME,
    description TEXT
);
