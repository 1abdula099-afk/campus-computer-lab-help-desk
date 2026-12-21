-- Query 1: Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- Query 2: How many devices are recorded under each status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY status;

-- Query 3: Which active laptops are available in the lab records?
SELECT device_id, assigned_to
FROM devices
WHERE device_type = 'Laptop' AND status = 'Active'
ORDER BY device_id;
