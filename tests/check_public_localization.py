"""Check the installed CK3 language list and player-facing Siege Reworked strings."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re


ENTRY = re.compile(r'^\s+([\w.]+):(\d*)\s+"((?:[^"\\]|\\.)*)"\s*$')
FORMAT = re.compile(r"\[[^\[\]]+\]|\$[\w.]+\$|#[A-Za-z][\w:]*|#!|\\[nrt\"\\]")
KEY = r'(?:srw_|rule_srw_|setting_srw_)[A-Za-z0-9_.]+'
SLOTS = r'text|tooltip|custom_tooltip|title|desc|confirm_text|selection_tooltip|localization_key|TITLE|DESC'


def file_hash(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def owned_references(source, game, english):
    """Direct UI strings, scripted loc arguments, and engine-derived display keys."""
    required = set()
    gui_expressions = []
    for path in sorted(source.rglob('*')):
        rel = path.relative_to(source)
        if rel.parts[0] not in ('common', 'events', 'gui', 'data_binding') or not path.is_file():
            continue
        raw = path.read_text(encoding='utf-8-sig')
        required.update(re.findall(r'\b(?:' + SLOTS + r')\s*=\s*"?(' + KEY + r')', raw))
        required.update(re.findall(r'\bname\s*=\s*(srw_\w+(?:army|party)_name)\b', raw))
        for message in re.findall(r'\bMESSAGE\s*=\s*(srw_parley\.\w+)', raw):
            required.update((message + '_t', message + '_desc'))
        if rel.parts[0] == 'events':
            required.update(re.findall(r'option\s*=\s*\{\s*name\s*=\s*(' + KEY + r')', raw))
        if rel.parts[:2] in [('common', 'modifiers'), ('common', 'decisions'), ('common', 'men_at_arms_types')]:
            names = re.findall(r'^(' + KEY + r')\s*=\s*\{', raw, re.M)
            required.update(names)
            if rel.parts[1] == 'men_at_arms_types':
                required.update(n + '_flavor' for n in names)
        if rel.parts[:2] == ('common', 'game_rules'):
            required.update('rule_' + n for n in re.findall(r'^(srw_\w+)\s*=\s*\{', raw, re.M))
            for setting in re.findall(r'^\s+(srw_\w+)\s*=\s*\{\}', raw, re.M):
                required.update(('setting_' + setting, 'setting_' + setting + '_desc'))
        if rel.parts[0] == 'gui':
            stock = game / rel
            stock_lines = set(stock.read_text(encoding='utf-8-sig').splitlines()) if stock.is_file() else set()
            for line in raw.splitlines():
                if line in stock_lines:
                    continue
                for expr in re.findall(r'\b(?:text|raw_text|tooltip)\s*=\s*"([^"]+)"', line):
                    if expr.startswith('['):
                        gui_expressions.append(expr)
                    elif not re.fullmatch(KEY, expr):
                        raise ValueError(f'Unexpected player-visible GUI literal at {rel}: {expr}')
    for expr in gui_expressions + list(english.values()):
        required.update(re.findall(r'\$(' + KEY + r')\$', expr))
        # Other single-quoted srw names in these bindings are script values, variables or custom loc providers.
        without_bindings = re.sub(r"(?:ScriptValue|Custom|Var|TopScope\.GetValue)\('srw_\w+'\)", '', expr)
        required.update(re.findall(r"'(" + KEY + r")'", without_bindings))
    return sorted(required)


def inspect(source, game):
    language_file = game / 'localization/languages.yml'
    languages = re.findall(r'^l_(\w+):\s*$', language_file.read_text(encoding='utf-8-sig'), re.M)
    root = source / 'localization'
    if not languages or {p.name for p in root.iterdir() if p.is_dir()} != set(languages):
        raise ValueError('Candidate language directories differ from the installed game')
    blocks, hashes = {}, {}
    for lang in languages:
        rows = {}
        for path in sorted((root / lang).glob('*.yml')):
            data = path.read_bytes()
            if not data.startswith(b'\xef\xbb\xbf') or not path.name.endswith('_l_' + lang + '.yml'):
                raise ValueError(f'Invalid encoding or filename: {path}')
            head, *lines = data.decode('utf-8-sig').splitlines()
            if head != f'l_{lang}:':
                raise ValueError(f'Invalid language header: {path}')
            for n, line in enumerate(lines, 2):
                if not line.strip() or line.lstrip().startswith('#'):
                    continue
                match = ENTRY.fullmatch(line)
                if not match or match[1] in rows or not match[3].strip():
                    raise ValueError(f'Malformed, duplicate or empty string {path}:{n}')
                key, variant, value = match.groups()
                if re.search(r'\b(?:TODO|TBD|FIXME|PLACEHOLDER|TRANSLATE_ME)\b|[\ufffd\ufeff]', value, re.I):
                    raise ValueError(f'Unfinished translation {lang}/{key}')
                if value.count('[') != value.count(']') or value.count('$') % 2 or re.search(r'\\(?![nrt"\\])', value):
                    raise ValueError(f'Malformed substitution or escape {lang}/{key}')
                tokens = FORMAT.findall(value)
                if sum(t.startswith('#') and t != '#!' for t in tokens) != tokens.count('#!'):
                    raise ValueError(f'Unbalanced formatting {lang}/{key}')
                rows[key] = (variant, value)
            hashes[path.relative_to(source).as_posix()] = file_hash(path)
        blocks[lang] = rows
    english = blocks['english']
    refs = owned_references(source, game, {k: v for k, (_, v) in english.items()})
    missing = sorted(set(refs) - english.keys())
    if missing:
        raise ValueError(f'Untranslated runtime references in English: {missing}')
    counts = {}
    for lang, rows in blocks.items():
        if rows.keys() != english.keys():
            raise ValueError(f'Key mismatch {lang}: {sorted(rows.keys() ^ english.keys())}')
        same = []
        for key, (variant, value) in rows.items():
            base_variant, base = english[key]
            if variant != base_variant or Counter(FORMAT.findall(base)) != Counter(FORMAT.findall(value)):
                raise ValueError(f'Substitution, variant or formatting mismatch: {lang}/{key}')
            if lang != 'english' and value == base and re.search(r'[a-zA-Z]', FORMAT.sub('', value)):
                if (lang, key, value) not in {('french', 'setting_srw_ai_siege_normal', 'Normal'),
                                              ('german', 'setting_srw_ai_siege_normal', 'Normal'),
                                              ('spanish', 'setting_srw_ai_siege_normal', 'Normal')}:
                    raise ValueError(f'Review unchanged English text: {lang}/{key}: {value}')
                same.append(key)
        counts[lang] = dict(required=len(english), present=len(rows), missing=0, invalid=0, shared_spelling=same)
    regex_files = [p for d in ('common', 'events', 'gui', 'data_binding') for p in (source / d).rglob('*')
                   if p.is_file() and re.search(r'(?i)\b(?:regex|regex_match|matches_regex)\b', p.read_text(encoding='utf-8-sig'))]
    if regex_files:
        raise ValueError(f'Localized regex consumers require review: {regex_files}')
    return dict(status='STATIC_PASS', languages=languages, counts=counts, required_keys=sorted(english),
                runtime_references=refs, regex='NOT_APPLICABLE', localization_sha256=hashes,
                installed_language_inventory_sha256=file_hash(language_file))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('game', type=Path, help='Installed Crusader Kings III/game directory')
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    result = inspect(args.source, args.game)
    if args.report:
        with args.report.open('x', encoding='utf-8') as handle:
            json.dump(result, handle, ensure_ascii=False, indent=2)
    print(result['status'], len(result['languages']), 'languages,', len(result['required_keys']), 'keys per language')
