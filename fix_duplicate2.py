#!/usr/bin/env python3
import re

# Read the file
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the pattern for the duplicate fabric_list_capacities registration
# It's the one after "Additional migration tools for capacity and Spark pool management"
# and has 4 parameters (schema, title/description object, and handler)

pattern = r'// Additional migration tools for capacity and Spark pool management\s*server\.tool\(\s*"fabric_list_capacities",.*?\);'

replacement = '// Additional migration tools for capacity and Spark pool management'

# Replace the duplicate with just the comment
new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Check if replacement was made
if new_content == content:
    # Try a different approach - find by unique content
    pattern2 = r'server\.tool\(\s*"fabric_list_capacities",\s*ListFabricCapacitiesSchema\.shape,\s*\{[^}]*title:[^}]*\},\s*async \(params: any\) => \{[^}]*ListFabricCapacitiesSchema\.shape[^}]*\n\);'
    new_content = re.sub(pattern2, '', new_content, flags=re.DOTALL)

if new_content != content:
    # Write the fixed content back
    with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Fixed duplicate fabric_list_capacities registration")
else:
    print("No changes made - pattern not found")