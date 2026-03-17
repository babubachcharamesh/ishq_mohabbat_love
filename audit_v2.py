import re
import textwrap
import os

path = r'e:\Ishq_Mohabbat_Love\main.py'
if not os.path.exists(path):
    print(f"File not found: {path}")
    exit(1)

with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Improved regex to find st.markdown calls
# It matches st.markdown( followed by anything until ), but handles nested parentheses to some extent
# For our purpose, we mostly care about the ones with triple quotes
matches = re.finditer(r'st\.markdown\(\s*(textwrap\.dedent\()?\s*["\']{3}(.*?)["\']{3}\s*\)?\s*,?\s*(.*?)?\)', content, re.DOTALL)

issue_found = False
for match in matches:
    full_call = match.group(0)
    has_dedent = match.group(1) is not None
    string_content = match.group(2)
    args = match.group(3) if match.group(3) else ""
    
    start_pos = match.start()
    line_no = content.count('\n', 0, start_pos) + 1
    
    # Check for HTML content
    is_html = '<div' in string_content or '<p>' in string_content or '<ul>' in string_content or '<style>' in string_content
    has_unsafe = 'unsafe_allow_html=True' in full_call
    
    if is_html:
        if not has_unsafe:
            print(f"ISSUE: Missing unsafe_allow_html=True at line {line_no}")
            issue_found = True
        
        # Check for indentation that might trigger code blocks in markdown
        # If any line in string_content starts with 4+ spaces and it's NOT dedented, it's a problem
        # Even if dedented, if the logic in main.py is messed up...
        if not has_dedent:
            # Check if the string lines are indented relative to the margin
            lines = string_content.split('\n')
            for line in lines:
                if line.strip() and line.startswith('    '):
                    print(f"ISSUE: Possible missing dedent at line {line_no} (HTML content is indented)")
                    issue_found = True
                    break

if not issue_found:
    print("No obvious st.markdown issues found by this script.")

# Check for the corrupted patterns specifically
corrupted_patterns = ['twrap.dedent("""twrap.dedent("""', 'rkdown(textwrap.dedent("""']
for pattern in corrupted_patterns:
    if pattern in content:
        idx = content.find(pattern)
        line_no = content.count('\n', 0, idx) + 1
        print(f"CORRUPTED pattern '{pattern}' at line {line_no}")
