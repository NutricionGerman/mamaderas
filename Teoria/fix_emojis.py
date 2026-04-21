import sys

def fix_file():
    with open('tp6-teoria.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Fix the checkmark inside JS
    target_checkmark = "d.querySelector('.proc-dot-circle').innerHTML = 'Ã¢Å“â€œ';"
    svg_checkmark = "d.querySelector('.proc-dot-circle').innerHTML = '<svg width=\"12\" height=\"12\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"3\"><polyline points=\"20 6 9 17 4 12\"/></svg>';"
    content = content.replace(target_checkmark, svg_checkmark)
    
    # 2. Fix the trophy emoji in complete screen
    target_trophy = '<div class="proc-complete-glow">Ã°Å¸Å½â€°</div>'
    svg_trophy = '<div class="proc-complete-glow"><svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2z"/></svg></div>'
    content = content.replace(target_trophy, svg_trophy)

    with open('tp6-teoria.html', 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)

    print("Replacement complete.")

if __name__ == '__main__':
    fix_file()
