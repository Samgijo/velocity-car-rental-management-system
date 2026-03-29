-- RentWheels Database - MySQL Version
-- Convert from SQL Server to MySQL syntax

CREATE DATABASE IF NOT EXISTS RentWheels DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE RentWheels;

-- Users Table
CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255) NOT NULL,
    is_admin TINYINT DEFAULT 0,  -- 0 for normal user, 1 for admin
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Cars Table
CREATE TABLE Cars (
    car_id INT AUTO_INCREMENT PRIMARY KEY,
    car_name VARCHAR(255) NOT NULL,
    brand VARCHAR(255) NOT NULL,
    model VARCHAR(255) NOT NULL,
    year INT NOT NULL,
    price_per_day DECIMAL(10,2) NOT NULL,
    image_url VARCHAR(500),
    is_available TINYINT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert Sample Cars
INSERT INTO Cars (car_name, brand, model, year, price_per_day, image_url) VALUES
('Tata Nexon', 'Tata', 'Nexon XZ+', 2023, 2500, 'nexon.jpg'),
('Maruti Suzuki Baleno', 'Maruti Suzuki', 'Baleno Zeta', 2023, 1600, 'baleno.jpg'),
('Hyundai Creta', 'Hyundai', 'Creta SX', 2023, 2200, 'creta.jpg'),
('Maruti Suzuki Ertiga', 'Maruti Suzuki', 'Ertiga ZDI+', 2023, 1800, 'ertiga.jpg'),
('Honda City', 'Honda', 'City VX', 2023, 2200, 'hondacity.jpg'),
('Jeep Compass', 'Jeep', 'Compass Limited', 2023, 3500, 'jeepcompass.jpg'),
('Mahindra XUV500', 'Mahindra', 'XUV500 W10', 2023, 3000, 'xuv500.jpg');

-- Bookings Table
CREATE TABLE Bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    car_id INT NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES Users(user_id) ON DELETE CASCADE,
    FOREIGN KEY (car_id) REFERENCES Cars(car_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Payments Table
CREATE TABLE Payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    tax DECIMAL(10,2) NOT NULL,
    total_amount DECIMAL(10,2) NOT NULL,
    payment_status VARCHAR(50) DEFAULT 'Pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (booking_id) REFERENCES Bookings(booking_id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ContactUs Table
CREATE TABLE ContactUs (
    message_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    message VARCHAR(1000) NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert sample admin user (update password hash as needed)
INSERT INTO Users (full_name, email, phone, password_hash, is_admin) VALUES
('Admin User', 'admin@rentwheels.com', '9876543210', 'hashed_password_here', 1);

-- Verify tables
SHOW TABLES;
