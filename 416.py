from datetime import datetime, timedelta

# Read the two timestamps
start_time = input().strip()
end_time = input().strip()

def convert_to_utc(time_str):
    # Split the string into date/time and timezone parts
    # Example: "2026-01-01 10:00:00 UTC+03:00"
    
    # Find where the timezone part starts (at "UTC")
    utc_pos = time_str.find("UTC")
    
    # Get the datetime part (everything before UTC)
    datetime_part = time_str[:utc_pos].strip()
    
    # Get the timezone part (UTC+03:00 or UTC-05:30)
    timezone_part = time_str[utc_pos:]
    
    # Parse the datetime
    dt = datetime.strptime(datetime_part, "%Y-%m-%d %H:%M:%S")
    
    # Get the sign (+ or -) and the offset values
    sign = timezone_part[3]  # character after UTC is + or -
    hours = int(timezone_part[4:6])
    minutes = int(timezone_part[7:9])
    
    # Calculate total offset in seconds
    total_offset = hours * 3600 + minutes * 60
    
    # Apply the sign
    if sign == '-':
        total_offset = -total_offset
    
    # Convert to UTC by subtracting the offset
    # If we're at UTC+3, UTC time is 3 hours behind
    utc_time = dt - timedelta(seconds=total_offset)
    
    return utc_time

# Convert both times to UTC
start_utc = convert_to_utc(start_time)
end_utc = convert_to_utc(end_time)

# Calculate the difference in seconds
difference = end_utc - start_utc
duration = int(difference.total_seconds())

print(duration)