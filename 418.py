import math

# Read input
x1, y1 = map(float, input().strip().split())
x2, y2 = map(float, input().strip().split())

def find_reflection_point(x1, y1, x2, y2):
    """
    Find point P = (x, 0) on x-axis such that:
    angle between AP and normal equals angle between BP and normal
    For x-axis mirror, normal is vertical line through P
    
    Using the law of reflection: the angle of incidence = angle of reflection
    This means that point B' (reflection of B across x-axis) and A and P are collinear
    
    Reflection of B across x-axis: (x2, -y2)
    """
    
    # If y1 and y2 have different signs, the straight line from A to reflected B crosses x-axis
    # But we need to be careful with special cases
    
    # Reflect point B across x-axis
    x2_reflected = x2
    y2_reflected = -y2
    
    # Find intersection of line through A and reflected B with x-axis (y=0)
    # Parametric form: (x, y) = (x1, y1) + t*(x2_reflected - x1, y2_reflected - y1)
    # Set y = 0: y1 + t*(y2_reflected - y1) = 0
    # Solve for t: t = -y1 / (y2_reflected - y1)
    
    # Handle special cases
    if y1 == 0:
        # A is already on x-axis, reflection point is A itself
        return x1, 0.0
    
    if y2 == 0:
        # B is on x-axis, the straight line from A to B hits x-axis at B
        return x2, 0.0
    
    # Check if denominator is zero (parallel to x-axis)
    if y2_reflected - y1 == 0:
        # This would mean y2_reflected = y1 → -y2 = y1 → y1 + y2 = 0
        # A and reflected B have same y-coordinate, line is horizontal
        # But horizontal line at y=y1 will never hit x-axis unless y1=0
        # If y1=0, handled above
        return float('inf'), 0.0  # No solution (should not happen with valid input)
    
    # Calculate t parameter
    t = -y1 / (y2_reflected - y1)
    
    # Calculate x-coordinate of intersection
    x = x1 + t * (x2_reflected - x1)
    
    return x, 0.0

# Find reflection point
x_reflection, y_reflection = find_reflection_point(x1, y1, x2, y2)

# Output with 10 decimal places
print(f"{x_reflection:.10f} {y_reflection:.10f}")