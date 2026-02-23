# Read number of commands
n = int(input().strip())

# Initialize variables
g = 0  # global variable
n_outer = 0  # outer function's variable (called 'n' in the problem)

# Process each command
for _ in range(n):
    command = input().strip().split()
    scope = command[0]
    value = int(command[1])
    
    if scope == "global":
        # global x adds value to g
        g += value
    elif scope == "nonlocal":
        # nonlocal x adds value to n (outer function's variable)
        n_outer += value
    elif scope == "local":
        # local x creates/changes a local variable that doesn't affect g or n
        # We don't need to track this variable since it doesn't affect the output
        pass

# Output final values
print(g, n_outer)