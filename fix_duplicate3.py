#!/usr/bin/env python3

# Read the file
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the second occurrence of fabric_list_capacities registration
# First occurrence is around line 1300, second is around line 1767
# We need to find the start and end of the second registration

output_lines = []
skip_mode = False
brace_count = 0
paren_count = 0
in_fabric_list_capacities = False

for i, line in enumerate(lines):
    line_num = i + 1
    
    # Check if this line contains the second fabric_list_capacities registration
    if not skip_mode and line_num > 1700:
        if '"fabric_list_capacities"' in line and 'server.tool(' in lines[i-1]:
            # Check if this is the 4-parameter version (the duplicate)
            # Look ahead to see if there's a {title: ...} object
            for j in range(i+1, min(i+10, len(lines))):
                if 'title:' in lines[j]:
                    # This is the duplicate, start skipping
                    skip_mode = True
                    in_fabric_list_capacities = True
                    # Start counting from the opening paren
                    paren_count = 1  # Already have one from server.tool(
                    brace_count = 0
                    # Skip this line
                    continue
    
    if skip_mode and in_fabric_list_capacities:
        # Count braces and parens to find the end
        paren_count += line.count('(') - line.count(')')
        brace_count += line.count('{') - line.count('}')
        
        # If we've closed all parens and braces, we've reached the end
        if paren_count <= 0 and brace_count <= 0:
            skip_mode = False
            in_fabric_list_capacities = False
            # Skip this line too (the closing paren/brace)
            continue
        # Skip this line
        continue
    
    # Not skipping, keep the line
    output_lines.append(line)

# Write the fixed content back
with open('/app/auto-mcp-upload/data/4572/src/index.ts', 'w', encoding='utf-8') as f:
    f.writelines(output_lines)

print("Fixed duplicate fabric_list_capacities registration")