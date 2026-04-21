import re

def fix_timeline():
    with open('tp6-teoria.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # The corrupted strings are inside innerHTML = 'SOMETHING'
    # We want to replace innerHTML = 'XXX'; with innerHTML = '<svg...>';
    
    # Let's find exactly the pattern inside the loop that marks dots as done.
    # From line 2074: d.classList.add('done');
    #                 d.querySelector('.proc-dot-circle').innerHTML = '....';
    
    svg_mark = "<svg width=\\\"12\\\" height=\\\"12\\\" viewBox=\\\"0 0 24 24\\\" fill=\\\"none\\\" stroke=\\\"currentColor\\\" stroke-width=\\\"3\\\"><polyline points=\\\"20 6 9 17 4 12\\\"/></svg>"
    
    # We'll use regex to be safe. We replace anything that is innerHTML = '...' but only those setting checkmarks.
    # Lines look like: d.querySelector('.proc-dot-circle').innerHTML = '...'
    
    def repl(m):
        # m.group(1) is the innerHTML = ' part
        # m.group(3) is the '; part
        val = m.group(2)
        if "svg" in val:
            return m.group(0) # already fixed
        if val.strip() == "":
             return m.group(0)
        # only replace if it's not a number (like i + 1)
        # the literal in the code is: d.querySelector('.proc-dot-circle').innerHTML = 'XXX';
        return m.group(1) + svg_mark + m.group(3)

    pattern = r"(d\.querySelector\('\.proc-dot-circle'\)\.innerHTML\s*=\s*')(.*?)(';)"
    
    new_content = re.sub(pattern, repl, content)
    
    with open('tp6-teoria.html', 'w', encoding='utf-8', newline='\n') as f:
        f.write(new_content)
        
    print("Fixed timeline dots successfully.")

if __name__ == '__main__':
    fix_timeline()
