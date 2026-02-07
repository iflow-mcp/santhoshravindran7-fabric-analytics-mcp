#!/usr/bin/env python3
import re

# Read the file
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find and remove the duplicate fabric_list_capacities registration
# We need to find the one that appears in the "Additional migration tools" section
output_lines = []
skip_mode = False
skip_start_line = None
parentheses_count = 0

for i, line in enumerate(lines):
    line_num = i + 1
    
    # Detect the start of the duplicate registration (the second one)
    if not skip_mode and line_num > 1700:
        if line.strip().startswith('// Additional migration tools for capacity and Spark pool management'):
            skip_start_line = line_num
        elif skip_start_line and line.strip().startswith('server.tool(') and '"fabric_list_capacities"' in line:
            # Start skipping from this point
            skip_mode = True
            continue
    
    if skip_mode:
        # Count parentheses to find the end of the tool registration
        parentheses_count += line.count('(') - line.count(')')
        
        # If we've closed all parentheses, we've reached the end of the tool registration
        if parentheses_count <= 0:
            skip_mode = False
            skip_start_line = None
            parentheses_count = 0
            # Skip the closing paren line and continue
            continue
        # Still in the middle of the tool registration, skip this line
        continue
    
    # Not skipping, keep the line
    output_lines.append(line)

# Write the fixed content back
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print("Fixed duplicate fabric_list_capacities registration")