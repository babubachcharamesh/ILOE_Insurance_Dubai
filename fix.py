import textwrap

with open('main.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

out_lines = []
in_markdown = False
markdown_lines = []
markdown_prefix = ''

for line in lines:
    if not in_markdown:
        # Looking for st.markdown(\"\"\" or st.markdown(f\"\"\"
        if 'st.markdown(\"\"\"' in line or 'st.markdown(f\"\"\"' in line:
            # Check if it's a single line markdown
            idx = line.find('\"\"\"')
            if '\"\"\"' in line[idx+3:]: 
                out_lines.append(line)
            else:
                in_markdown = True
                markdown_lines.append(line)
        else:
            out_lines.append(line)
    else:
        markdown_lines.append(line)
        if '\"\"\"' in line:
            in_markdown = False
            # Dedent the lines between the first and last line
            first_line = markdown_lines[0]
            last_line = markdown_lines[-1]
            middle_lines = markdown_lines[1:-1]
            
            # Find the minimum indentation of non-empty middle lines
            min_indent = None
            for ml in middle_lines:
                if ml.strip():
                    indent = len(ml) - len(ml.lstrip())
                    if min_indent is None or indent < min_indent:
                        min_indent = indent
                        
            if min_indent is not None and min_indent > 0:
                new_middle = []
                for ml in middle_lines:
                    if ml.strip():
                        new_middle.append(ml[min_indent:])
                    else:
                        new_middle.append('\n')
                out_lines.append(first_line)
                out_lines.extend(new_middle)
                out_lines.append(last_line)
            else:
                out_lines.extend(markdown_lines)
            markdown_lines = []

with open('main.py', 'w', encoding='utf-8') as f:
    f.writelines(out_lines)
print('Done!')
