import re

with open('main.py', 'r', encoding='utf-8') as f:
    content = f.read()

def replacer(match):
    string_block = match.group(0)
    # Check if it has HTML-like tags
    if re.search(r'<(div|span|p|ul|ol|li|b|h1|h2|h3|h4|br|table|tr|td|th)[^>]*>', string_block, re.IGNORECASE):
        lines = string_block.split('\n')
        new_lines = [lines[0]] 
        for line in lines[1:-1]:
            new_lines.append(line.lstrip())
        if len(lines) > 1:
            new_lines.append(lines[-1].lstrip())
        return '\n'.join(new_lines)
    return string_block

new_content = re.sub(r'\"\"\"(.*?)\"\"\"', replacer, content, flags=re.DOTALL)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(new_content)
print('Done fix3!')
