import math

# Read input
r = float(input())
x1, y1 = map(float, input().split())
x2, y2 = map(float, input().split())

# Helper function: distance between two points
def dist(a, b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

# Points
p1 = (x1, y1)
p2 = (x2, y2)

# Distances from circle center (0,0)
d1 = dist(p1, (0,0))
d2 = dist(p2, (0,0))

# If both points are outside circle, check if line intersects circle
def line_circle_intersect(p1, p2, r):
    # Line: p1 + t*(p2-p1)
    x1, y1 = p1
    x2, y2 = p2
    dx = x2 - x1
    dy = y2 - y1
    a = dx*dx + dy*dy
    b = 2*(dx*x1 + dy*y1)
    c = x1*x1 + y1*y1 - r*r
    disc = b*b - 4*a*c
    if disc < 0:
        return False
    t1 = (-b - math.sqrt(disc))/(2*a)
    t2 = (-b + math.sqrt(disc))/(2*a)
    return (0 < t1 < 1) or (0 < t2 < 1)

# If the straight line doesn't cross the circle, use direct distance
if not line_circle_intersect(p1, p2, r):
    ans = dist(p1, p2)
else:
    # Tangent length from point to circle
    def tangent_length(d):
        return math.sqrt(d*d - r*r)
    # Angles of tangents
    angle1 = math.acos(r/d1)
    angle2 = math.acos(r/d2)
    # Angle between points from circle center
    theta = math.atan2(y2, x2) - math.atan2(y1, x1)
    # Normalize angle to [0, pi]
    theta = abs((theta + math.pi*2) % (2*math.pi))
    if theta > math.pi:
        theta = 2*math.pi - theta
    # Arc length along circle
    arc = r * (theta - angle1 - angle2)
    # Total path = tangent1 + tangent2 + arc
    ans = tangent_length(d1) + tangent_length(d2) + arc

print("{:.10f}".format(ans))
