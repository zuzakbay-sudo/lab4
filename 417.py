import math

# Read input
R = float(input().strip())
x1, y1 = map(float, input().strip().split())
x2, y2 = map(float, input().strip().split())

def distance_from_origin(x, y):
    """Calculate distance from point to origin (0,0)"""
    return math.sqrt(x*x + y*y)

def point_on_segment(p, a, b):
    """Check if point p lies on segment AB"""
    # Vector AB and AP
    ab_x = b[0] - a[0]
    ab_y = b[1] - a[1]
    ap_x = p[0] - a[0]
    ap_y = p[1] - a[1]
    
    # Dot product and squared length
    dot = ap_x * ab_x + ap_y * ab_y
    ab_len_sq = ab_x*ab_x + ab_y*ab_y
    
    if ab_len_sq == 0:  # A and B are the same point
        return p == a
    
    # Check if projection parameter is between 0 and 1
    t = dot / ab_len_sq
    return 0 <= t <= 1

# Find intersection points of line AB with circle
# Parametric equation: (x,y) = (x1,y1) + t*(dx,dy) where 0<=t<=1
dx = x2 - x1
dy = y2 - y1

# Solve quadratic equation for t: |P0 + t*V|^2 = R^2
# (x1 + t*dx)^2 + (y1 + t*dy)^2 = R^2
# t^2*(dx^2+dy^2) + 2t*(x1*dx + y1*dy) + (x1^2+y1^2 - R^2) = 0

a = dx*dx + dy*dy
b = 2*(x1*dx + y1*dy)
c = x1*x1 + y1*y1 - R*R

# Special case: if a == 0, then points A and B are the same
if a == 0:
    # Check if the point is inside the circle
    if distance_from_origin(x1, y1) <= R:
        print("0.0000000000")
    else:
        print("0.0000000000")
    exit()

# Calculate discriminant
discriminant = b*b - 4*a*c

# If discriminant < 0, no intersection points
if discriminant < 0:
    # Check if the entire segment is inside the circle
    if distance_from_origin(x1, y1) <= R and distance_from_origin(x2, y2) <= R:
        # Entire segment is inside
        length = math.sqrt((x2-x1)**2 + (y2-y1)**2)
        print(f"{length:.10f}")
    else:
        # No intersection and not inside
        print("0.0000000000")
    exit()

# Calculate intersection parameters
sqrt_disc = math.sqrt(discriminant)
t1 = (-b - sqrt_disc) / (2*a)
t2 = (-b + sqrt_disc) / (2*a)

# Sort t values
t_intersections = sorted([t for t in [t1, t2] if 0 <= t <= 1])

# Check if endpoints are inside
start_inside = distance_from_origin(x1, y1) <= R
end_inside = distance_from_origin(x2, y2) <= R

if start_inside and end_inside:
    # Both endpoints inside - entire segment
    length = math.sqrt(dx*dx + dy*dy)
    
elif start_inside and not end_inside:
    # Start inside, end outside - part from start to first intersection
    if t_intersections:
        t = t_intersections[0]
        length = t * math.sqrt(dx*dx + dy*dy)
    else:
        length = 0
        
elif not start_inside and end_inside:
    # Start outside, end inside - part from last intersection to end
    if t_intersections:
        t = t_intersections[-1]
        length = (1 - t) * math.sqrt(dx*dx + dy*dy)
    else:
        length = 0
        
elif t_intersections:
    # Both outside but line passes through circle
    # Part between the two intersection points
    if len(t_intersections) == 2:
        length = (t_intersections[1] - t_intersections[0]) * math.sqrt(dx*dx + dy*dy)
    else:
        length = 0
else:
    length = 0

print(f"{length:.10f}")