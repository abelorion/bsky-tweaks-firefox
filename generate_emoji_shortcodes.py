import json
import re
import urllib.request
from pathlib import Path

url = 'https://cdn.jsdelivr.net/npm/emojibase-data@17.0.0/en/shortcodes/joypixels.json'


def decode_emoji(key: str) -> str:
    try:
        return ''.join(chr(int(part, 16)) for part in key.split('-'))
    except ValueError:
        return key


with urllib.request.urlopen(url, timeout=30) as response:
    data = json.load(response)

entries = {}
for emoji_key, shortcodes in data.items():
    emoji = decode_emoji(emoji_key)
    codes = shortcodes if isinstance(shortcodes, list) else [shortcodes]
    for code in codes:
        if not code:
            continue

        normalized = code.strip().lower()
        normalized = normalized.replace(' ', '_')
        normalized = re.sub(r'[^a-z0-9_+-]', '_', normalized)
        normalized = re.sub(r'_+', '_', normalized).strip('_')
        if not normalized:
            continue

        entries.setdefault(normalized, emoji)

lines = ['  const emojiShortcodes = {']
for name, emoji in entries.items():
    lines.append(f"    {json.dumps(name)}: {json.dumps(emoji)},")
lines.append('  };')
output = '\n'.join(lines)
print(output)

output_path = Path(__file__).resolve().with_name('joypixels_shortcodes.json')
output_path.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(f'Wrote {len(entries)} shortcodes to {output_path.name}')
