#!/usr/bin/env python3
"""Make the Dr. Usborne narration clips for every sparkle page.

Each page holds its own narration scripts (the <div class="vo" data-clip="..."> cards).
For every clip that has no audio yet, this script asks ElevenLabs for the speech with
word timings, saves audio/<page key>-<clip>.mp3 next to the page, and writes the audio
path and word timings into the page's page-assets block, so the visuals follow his words.

Needs only Python 3.8+ (no extra packages) and an ElevenLabs API key from the account
that owns the Dr. Usborne voice.

  Windows PowerShell:  $env:ELEVENLABS_API_KEY = "your key"
  Mac / Linux:         export ELEVENLABS_API_KEY="your key"

  python tools/make_narration.py --dry-run     # list what would be made and the character count
  python tools/make_narration.py               # make every missing clip
  python tools/make_narration.py --only l804_div --force   # remake one clip
"""
import argparse, base64, glob, json, os, re, sys, urllib.request, urllib.error

VOICE = 'QvfyEdbHtQOXIIXcAs3K'   # Dr. Oswaldo Usborne
MODEL = 'eleven_multilingual_v2'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET_RE = re.compile(r'(<script type="application/json" id="page-assets">)(.*?)(</script>)', re.S)
CFG_RE = re.compile(r'<script type="application/json" id="page-config">(.*?)</script>', re.S)
VO_RE = re.compile(r'<div class="vo" data-clip="([^"]+)">.*?<script type="application/json" class="vo-script">(.*?)</script>', re.S)


def clips_in(html):
    for m in VO_RE.finditer(html):
        steps = json.loads(m.group(2))['steps']
        yield m.group(1), ' '.join(s.strip() for s in steps)


def tts(text, voice, model, key):
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps?output_format=mp3_44100_128'
    body = json.dumps({'text': text, 'model_id': model,
                       'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8}}).encode()
    req = urllib.request.Request(url, data=body, headers={'xi-api-key': key, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit(f'ElevenLabs said {e.code}: {e.read().decode(errors="replace")[:400]}')


def words_from_alignment(text, al):
    """One [start, end, word] per whitespace-separated word, the same split the page player uses."""
    chars, st, en = al['characters'], al['character_start_times_seconds'], al['character_end_times_seconds']
    if ''.join(chars) != text:   # the API echoes the text; fall back to positional mapping if it differs
        chars = list(text)[:len(st)]
    out, cur, s0, e0 = [], '', None, None
    for c, s, e in zip(chars, st, en):
        if c.isspace():
            if cur: out.append([round(s0, 2), round(e0, 2), cur]); cur = ''
            continue
        if not cur: s0 = s
        cur += c; e0 = e
    if cur: out.append([round(s0, 2), round(e0, 2), cur])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--force', action='store_true', help='remake clips that already have audio')
    ap.add_argument('--only', nargs='*', help='clip names to make, e.g. l804_mult')
    ap.add_argument('--voice', default=VOICE)
    ap.add_argument('--model', default=MODEL)
    a = ap.parse_args()
    key = os.environ.get('ELEVENLABS_API_KEY')
    if not a.dry_run and not key:
        sys.exit('Set ELEVENLABS_API_KEY first (see the top of this file).')

    total, made = 0, 0
    for page in sorted(glob.glob(os.path.join(ROOT, 's2', '**', '*.html'), recursive=True)):
        html = open(page, encoding='utf-8').read()
        am = ASSET_RE.search(html)
        if not am or 'class="vo"' not in html:
            continue
        assets = json.loads(am.group(2))
        cfg = json.loads(CFG_RE.search(html).group(1)) if CFG_RE.search(html) else {}
        prefix = cfg.get('key', os.path.splitext(os.path.basename(page))[0])
        changed = False
        for clip, text in clips_in(html):
            if a.only and clip not in a.only: continue
            if (assets.get(clip) or {}).get('audio') and not a.force: continue
            rel = os.path.relpath(page, ROOT)
            total += len(text)
            print(f'{"would make" if a.dry_run else "making"} {clip:<14} {len(text):>5} chars  {rel}')
            if a.dry_run: continue
            res = tts(text, a.voice, a.model, key)
            fname = f"{prefix}-{clip.split('_', 1)[-1]}.mp3".replace('_', '-')
            adir = os.path.join(os.path.dirname(page), 'audio'); os.makedirs(adir, exist_ok=True)
            open(os.path.join(adir, fname), 'wb').write(base64.b64decode(res['audio_base64']))
            words = words_from_alignment(text, res['alignment'])
            if len(words) != len(text.split()):
                print(f'   warning: {len(words)} timed words vs {len(text.split())} script words; steps may drift')
            assets[clip] = {'audio': f'audio/{fname}', 'words': words}
            changed = True; made += 1
        if changed:
            new = json.dumps(assets, ensure_ascii=False)
            html = html[:am.start(2)] + new + html[am.end(2):]
            open(page, 'w', encoding='utf-8').write(html)
    if a.dry_run:
        print(f'\nNothing was made. That run would use about {total} characters of ElevenLabs credit.')
    else:
        print(f'\nMade {made} clips ({total} characters). Commit the new audio files and the updated pages.')


if __name__ == '__main__':
    main()
