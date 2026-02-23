from datetime import datetime, timedelta
import re

def parse_to_utc(datetime_str):
    """
    Parse date string in format "YYYY-MM-DD UTC±HH:MM" and convert to UTC midnight
    """
    # Split into date and timezone parts
    date_part, timezone_part = datetime_str.split()
    
    # Parse the date
    dt = datetime.strptime(date_part, "%Y-%m-%d")
    
    # Parse timezone offset
    tz_match = re.match(r'UTC([+-])(\d{2}):(\d{2})', timezone_part)
    if not tz_match:
        raise ValueError(f"Invalid timezone format: {timezone_part}")
    
    sign, hours, minutes = tz_match.groups()
    
    # Calculate offset in hours
    offset_hours = int(hours)
    offset_minutes = int(minutes)
    
    # Convert to total offset in hours (with sign)
    total_offset = offset_hours + offset_minutes/60.0
    if sign == '-':
        total_offset = -total_offset
    
    # Convert to UTC: local midnight UTC+3 means UTC is 3 hours behind
    # So UTC time = local time - offset
    utc_time = dt - timedelta(hours=total_offset)
    
    return utc_time

# Read input
time1_str = input().strip()
time2_str = input().strip()

# Convert both to UTC
utc1 = parse_to_utc(time1_str)
utc2 = parse_to_utc(time2_str)

# Calculate absolute difference in days
diff = abs((utc2 - utc1).total_seconds())
days = int(diff // (24 * 3600))

print(days)