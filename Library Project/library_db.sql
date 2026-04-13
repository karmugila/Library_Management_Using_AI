CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

-- USERS TABLE
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(50) NOT NULL
);

-- BOOKS TABLE
CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    author VARCHAR(100),
    quantity INT,
    issued INT DEFAULT 0
);

-- DEFAULT LOGIN
INSERT INTO users (username, password)
VALUES ('admin', 'admin');
show tables;
