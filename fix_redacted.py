import re

# Read file
with open('data/lost_internet_fs.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Find and replace the malformed section
# Split at the line with [REDACTED]` and find what needs fixing
lines = content.split('\n')

# Find the problematic line and reconstruct
output_lines = []
i = 0
while i < len(lines):
    if '[REDACTED]`,' in lines[i]:
        # This line has the problem - fix it
        output_lines.append("    'solution_hidden.txt': `[REDACTED]`,")
        output_lines.append("    ")
        # Skip all lines until we hit 'credits.txt'
        i += 1
        while i < len(lines) and "'credits.txt':" not in lines[i]:
            i += 1
        # Continue without incrementing i, as the while loop will handle it
        continue
    else:
        output_lines.append(lines[i])
    i += 1

# Write back
with open('data/lost_internet_fs.js', 'w', encoding='utf-8') as f:
    f.write('\n'.join(output_lines))

print('Fixed!')
