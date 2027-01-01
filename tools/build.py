"""Validate the kit, generate the GitHub copy blocks and build an offline ZIP."""
import argparse
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'
PAGES = ROOT / 'try'
TEST_KEYS = {'english', 'example', 'expect', 'follow_up', 'check'}


def require(condition, what):
    if not condition:
        raise ValueError(what)


def read(path):
    return path.read_text(encoding='utf-8')


def parse_skill(folder):
    ident = folder.name
    require(len(ident) <= 64 and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ident),
            f'Invalid skill name: {ident}')
    require(not folder.is_symlink() and folder.is_dir(), f'Invalid folder: {folder}')
    for path in folder.iterdir():
        require(path.name in {'SKILL.md', 'skill.yaml'} and path.is_file()
                and not path.is_symlink(), f'Unexpected file: {path}')
    raw = read(folder / 'SKILL.md').strip()
    match = re.fullmatch(r'---\n(.+?)\n---\n+#[ ]([^\n]+)\n\n(.+)', raw, re.S)
    require(match, f'{ident}: missing frontmatter, heading or body')
    front, title, body = match.groups()
    fields = yaml.safe_load(front)
    require(isinstance(fields, dict) and set(fields) == {'name', 'description'}
            and fields['name'] == ident, f'{ident}: frontmatter does not match folder')
    desc = fields['description']
    require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024
            and '\n' not in desc, f'{ident}: invalid description')
    require(title.strip() and body.strip() and '````' not in raw
            and '[TODO:' not in raw, f'{ident}: unfinished or invalid instructions')
    meta = {'name': ident, 'title': title, 'description': desc,
            'category': 'Productivity', 'include_in_prompt': True}
    return raw, meta


def render(skill, meta, config, case):
    title = meta['title']
    name = meta['name']
    return f"""[← 百寶袋](../README.md)　·　[原始技能](../skills/{name}/SKILL.md)　·　[技能設定](../skills/{name}/skill.yaml)

# {title}｜{case['english']}

## 先試一次

複製下方整段貼給 Muse。最下方是虛構測試題，也可以換成自己的任務。這一步只在對話中試用。

````text
請只在這次對話套用下列「{title}」技能，依我的語言回覆。請勿安裝或寫入長期記憶。
【技能開始】
{skill}
【技能結束】

【任務】
{case['example']}
````

<details>
<summary>看第一題的驗收重點</summary>

{case['expect']}

</details>

## 再問一題

在同一個對話貼這段，看看條件改變後，Muse 會不會連答案一起修正。

```text
{case['follow_up']}
```

<details>
<summary>看第二題的驗收重點</summary>

{case['check']}

</details>

## 想留著下次用

試過滿意再貼。請在剛才的對話使用，避免把測試題或聊天內容存進技能。

```text
請先確認你支援自訂技能，而且還看得到我剛才提供的「{title}」技能全文。
若任一項不成立，請說明限制並停止。只新增 {name}，沿用你目前的自訂技能機制。
只將【技能開始】和【技能結束】之間的原始內容存為 SKILL.md，不包含界線、本次任務、測試資料或對話。
若環境需要獨立的 skill.yaml，使用以下設定。
{config.rstrip()}

遇到同名技能時只比較差異，先不要覆寫。不要執行外部程式、改全域設定或更動排程。
完成後回讀兩份內容中實際保存的部分，確認名稱與規則一致，並測試能否用名稱找到。
分開回報是否存檔、是否找得到、是否已在新對話驗證。沒有測到的請標示未驗證。
```

另開對話，說「請用{title}」再貼第一題的任務。也可以再開一個對話只貼任務，分開測試指定使用和自動觸發。若無法保存，直接重用第一段即可。
"""


def generate(write):
    cases = yaml.safe_load(read(ROOT / 'tests/cases.yml'))
    require(isinstance(cases, dict) and cases, 'No test cases')
    require(set(cases) == {p.name for p in SKILLS.iterdir()}, 'Cases and skills differ')
    if write:
        PAGES.mkdir(exist_ok=True)
    source_files = []
    for name, case in cases.items():
        folder = SKILLS / name
        raw, meta = parse_skill(folder)
        require(set(case) == TEST_KEYS and all(isinstance(v, str) and v.strip()
                and '```' not in v for v in case.values()), f'{name}: invalid cases')
        config = yaml.safe_dump(meta, allow_unicode=True, width=2000, sort_keys=False)
        page = render(raw, meta, config, case)
        for path, value in [(folder / 'skill.yaml', config), (PAGES / f'{name}.md', page)]:
            if write:
                path.write_text(value, encoding='utf-8', newline='\n')
            require(path.is_file() and read(path) == value, f'{path}: run with --write')
        source_files.extend([folder / 'SKILL.md', folder / 'skill.yaml'])
    require({p.stem for p in PAGES.glob('*.md')} == set(cases), 'Orphan try pages')
    print(f'{len(cases)} skills, {len(cases) * 2} manual scenarios, copy blocks in sync')
    return source_files


def check_links():
    home = read(ROOT / 'README.md')
    for page in PAGES.glob('*.md'):
        require(f'(try/{page.name})' in home, f'Missing on home page: {page}')
    for file in [*ROOT.glob('*.md'), *PAGES.glob('*.md'), *ROOT.glob('docs/*.md')]:
        prose = re.sub(r'^(\x60{3,})[^\n]*\n.*?^\1$', '', read(file), flags=re.M | re.S)
        prose = re.sub(r'`[^`\n]*`', '', prose)
        for link in re.findall(r'\]\(([^)]+)\)', prose):
            if link.startswith(('https://', '#')):
                continue
            path = (file.parent / link.split('#')[0]).resolve()
            require(path.is_relative_to(ROOT) and path.exists(), f'{file}: broken {link}')


def build_zip(files):
    dest = ROOT / 'dist/muse-skill-kit.zip'
    dest.parent.mkdir(exist_ok=True)
    files = [ROOT / 'LICENSE', ROOT / 'START.md', ROOT / 'QUICKSTART.md', *files]
    with ZipFile(dest, 'w') as archive:
        for path in files:
            entry = ZipInfo(path.relative_to(ROOT).as_posix())
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, read(path).encode('utf-8'), compress_type=ZIP_DEFLATED)
    with ZipFile(dest) as archive:
        require(archive.testzip() is None and len(archive.namelist()) == len(files),
                'Archive validation failed')
    print(f'ZIP verified: {dest.name}, {len(files)} files')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate pages and skill.yaml')
    parser.add_argument('--zip', action='store_true', help='package only skills and user docs')
    args = parser.parse_args()
    sources = generate(args.write)
    check_links()
    if args.zip:
        build_zip(sources)
