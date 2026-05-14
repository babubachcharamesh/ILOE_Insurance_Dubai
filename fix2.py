with open('main.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

out_lines = []
in_markdown = False
markdown_lines = []

for line in lines:
    if not in_markdown:
        if 'st.markdown(\"\"\"' in line or 'st.markdown(f\"\"\"' in line:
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
            first_line = markdown_lines[0]
            last_line = markdown_lines[-1]
            middle_lines = markdown_lines[1:-1]
            
            if 'unsafe_allow_html=True' in last_line:
                new_middle = []
                for ml in middle_lines:
                    if ml.strip():
                        new_middle.append(ml.lstrip())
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
