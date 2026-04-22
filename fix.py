import os
import re
import urllib.parse

directory = r'd:\BUSINESS WEBSITE'

for filename in os.listdir(directory):
    if filename.endswith('.html'):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace spaces with %20 in the IMAGES paths
        new_content = re.sub(
            r'src="IMAGES/([^"]+)"',
            lambda m: 'src="IMAGES/' + urllib.parse.quote(m.group(1)) + '"',
            content
        )
        
        if new_content != content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print(f"Updated {filename}")
