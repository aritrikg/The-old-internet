import re

# Read the file
with open('data/lost_internet_fs.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace solution.txt content
pattern = r"'solution\.txt': `SPOILER WARNING.*?imagination\.`"
replacement = "'solution.txt': `[FILE CORRUPTED - CHECKSUM MISMATCH]\nThis file contained detailed instructions but has been redacted.\nVerify integrity: sha256sum solution.txt\nContact archivist for recovery procedures.`"
new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Write back
with open('data/lost_internet_fs.js', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('File updated successfully - solution.txt content redacted')
