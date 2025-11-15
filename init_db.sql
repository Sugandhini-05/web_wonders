-- Run this in your MySQL server to create the table
CREATE TABLE IF NOT EXISTS items (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    item_type ENUM('lost','found') NOT NULL,
    location VARCHAR(255),
    contact VARCHAR(100),
    date_reported DATE,
    status ENUM('open','resolved') DEFAULT 'open'
);

-- CREATE TABLE items_lost (
--     id INT AUTO_INCREMENT PRIMARY KEY,
--     title VARCHAR(255) NOT NULL,
--     description TEXT,
--     item_type ENUM('lost','found') NOT NULL,
--     location VARCHAR(255),
--     contact VARCHAR(100),
--     date_reported DATE,
--     status ENUM('open','resolved') DEFAULT 'open'
-- );

