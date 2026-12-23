"""Keep the profile introduction and contact details independent of the repository list."""
from html import escape
from pathlib import Path
from projects import OWNER, fetch, replace_list

BADGES = {
    966813130: ('paper', '排版模板'),
    1024000559: ('terminal', '配置脚本'),
    1086299510: ('windows', '双系统笔记'),
    1507994044: ('web', '网站源码'),
    902418896: ('profile', '个人资料'),
}


def badge(name):
    label = name if len(name) <= 32 else name[:30] + '…'
    width = max(108, 47 + 8 * len(label))
    return width, f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="38" viewBox="0 0 {width} 38" role="img" aria-label="{name}">
  <style>
    rect {{ fill:#f6f8fc; stroke:#dce2ea }}
    text {{ fill:#242a34; font:13px monospace }}
    @media (prefers-color-scheme:dark) {{
      rect {{ fill:#151b25; stroke:#303947 }}
      text {{ fill:#ebeff5 }}
    }}
  </style>
  <rect x="1" y="1" width="{width-2}" height="36" rx="9"/>
  <path d="M10 13h6l3 3h9l-2 10H10Z" fill="#b3c3ff" stroke="#4166ff" stroke-width="1.4" stroke-linejoin="round"/>
  <text x="35" y="24">{label}</text>
</svg>
'''


def render(repos):
    lines = ['<p align="center">']
    generated = Path('assets/repos')
    files = {}
    for repo in repos:
        name = escape(repo['name'])
        key = repo['id']
        if key in BADGES:
            icon, title = BADGES[key]
            src, alt, width = f'assets/{icon}.svg', f'{title} · {name}', 108
        else:
            src = generated / f'{key}.svg'
            alt = name
            width, files[src] = badge(name)
        lines.append(f'  <a href="https://github.com/{OWNER}/{name}" title="{name}">'
                     f'<img src="./{src}" alt="{alt}" width="{width}" height="38"></a>')
    lines.append('</p>')
    replace_list('README.md', '\n'.join(lines), len(repos))
    for path, svg in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(svg, encoding='utf-8')
    for path in generated.glob('*.svg'):
        if path.stem.isdecimal() and path not in files:
            path.unlink()


if __name__ == '__main__':
    render(fetch())
