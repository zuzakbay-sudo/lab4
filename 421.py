import importlib

# Read number of queries
n = int(input().strip())

# Process each query
for _ in range(n):
    module_path, attribute = input().strip().split()
    
    try:
        # Try to import the module
        module = importlib.import_module(module_path)
        
        # Check if attribute exists in the module
        if hasattr(module, attribute):
            # Get the attribute
            attr = getattr(module, attribute)
            
            # Check if it's callable
            if callable(attr):
                print("CALLABLE")
            else:
                print("VALUE")
        else:
            print("ATTRIBUTE_NOT_FOUND")
            
    except ImportError:
        # Module import failed
        print("MODULE_NOT_FOUND")