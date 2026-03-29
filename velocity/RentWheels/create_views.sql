-- Create Database Views for RentWheels Analytics

-- View 1: Booking Summary
CREATE OR REPLACE VIEW BookingSummary AS
SELECT 
    B.booking_id,
    U.full_name,
    U.email,
    C.car_name,
    B.start_date,
    B.end_date,
    B.total_price,
    B.status,
    P.payment_status,
    P.total_amount
FROM Bookings B
JOIN Users U ON B.user_id = U.user_id
JOIN Cars C ON B.car_id = C.car_id
LEFT JOIN Payments P ON B.booking_id = P.booking_id;

-- View 2: Revenue Report
CREATE OR REPLACE VIEW RevenueReport AS
SELECT 
    DATE(P.created_at) AS payment_date,
    COUNT(DISTINCT B.booking_id) AS total_bookings,
    SUM(P.amount) AS total_revenue,
    SUM(P.tax) AS total_tax,
    SUM(P.total_amount) AS net_revenue
FROM Payments P
JOIN Bookings B ON P.booking_id = B.booking_id
GROUP BY DATE(P.created_at);

-- View 3: Car Availability
CREATE OR REPLACE VIEW CarAvailability AS
SELECT 
    C.car_id,
    C.car_name,
    C.price_per_day,
    COUNT(B.booking_id) AS total_bookings,
    SUM(CASE WHEN B.status = 'Confirmed' THEN 1 ELSE 0 END) AS active_bookings
FROM Cars C
LEFT JOIN Bookings B ON C.car_id = B.car_id
GROUP BY C.car_id, C.car_name, C.price_per_day;
