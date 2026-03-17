import re

path = r'e:\Ishq_Mohabbat_Love\main.py'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Find all st.markdown calls that use triple quotes
# This regex searches for st.markdown( then optionally some space/dedent, then triple quotes
matches = re.finditer(r'st\.markdown\s*\(\s*(textwrap\.dedent\s*\(\s*)?["\']{3}', content)

count = 0
for match in matches:
    count += 1
    start = match.start()
    is_dedented = match.group(1) is not None
    line_no = content.count('\n', 0, start) + 1
    
    # Check if this call has unsafe_allow_html=True
    # We'll look forward from the match until the next );
    # This is rough but should work for identifying missing ones
    rest = content[start:start+2000] # Look ahead 2KB
    end_of_call = rest.find('"""),')
    if end_of_call == -1:
        end_of_call = rest.find("'''),")
    
    if end_of_call != -1:
        call_segment = rest[:end_of_call+50] # Include a bit after the closing quotes
        has_unsafe = 'unsafe_allow_html=True' in call_segment
    else:
        has_unsafe = "Unknown (couldn't find end of call)"
        call_segment = rest[:100]

    if not is_dedented:
        print(f"L{line_no}: MISSING dedent")
    if has_unsafe is False:
        print(f"L{line_no}: MISSING unsafe_allow_html")

# Check for corrupted patterns specifically
corrupted = ["arkdown", "rkdown", "twrap.dedent"]
for word in corrupted:
    # Find words not preceded by 'st.' for markdown, or 'textwrap.' for dedent
    # We'll just look for suspiciously short fragments
    if word == "arkdown":
        for m in re.finditer(r'(?<!st\.)markdown', content):
            print(f"L{content.count('\n', 0, m.start())+1}: Suspect 'markdown' without 'st.'")
    elif word == "rkdown":
        # Check if 'rkdown' appears as a separate token or at the start of a mangled word
        for m in re.finditer(r'[^st\.\w]rkdown', content):
             print(f"L{content.count('\n', 0, m.start())+1}: Suspect 'rkdown'")
    elif word == "twrap.dedent":
        for m in re.finditer(r'(?<!textwrap\.)dedent', content):
            # If it's not textwrap.dedent, but it is dedent
             print(f"L{content.count('\n', 0, m.start())+1}: Suspect 'dedent' without 'textwrap.'")

print(f"Total st.markdown calls found: {count}")
