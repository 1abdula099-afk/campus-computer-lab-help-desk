SELECT device_id, assigned_to
FROM devices
WHERE device_type = 'Laptop' AND status = 'Active'
ORDER BY device_id;