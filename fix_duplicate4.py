#!/usr/bin/env python3

# Read the file
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace only the duplicate fabric_list_capacities registration
# The duplicate is the 4-parameter version after "Additional migration tools"

# Split by the comment line
parts = content.split('// Additional migration tools for capacity and Spark pool management')

if len(parts) > 1:
    before = parts[0]
    after = parts[1]
    
    # In the 'after' part, find and remove the fabric_list_capacities registration
    # It starts with server.tool( and has fabric_list_capacities, ListFabricCapacitiesSchema.shape, {title...
    # and ends before the next server.tool( for fabric_assign_capacity
    
    import re
    
    # Pattern to match the duplicate registration
    pattern = r'server\.tool\(\s*"fabric_list_capacities",\s*ListFabricCapacitiesSchema\.shape,\s*\{[^}]*title:[^}]*description:[^}]*\},\s*async \(params: any\) => \{.*?\n\);'
    
    after_fixed = re.sub(pattern, '', after, flags=re.DOTALL)
    
    # Reconstruct
    new_content = before + '// Additional migration tools for capacity and Spark pool management' + after_fixed
    
    if new_content != content:
        with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Fixed duplicate fabric_list_capacities registration")
    else:
        print("No changes made - pattern not found")
else:
    print("Comment not found")