#!/usr/bin/env python3
"""Send one question (stdin), plus any --file, to the newest Flash model of the Gemini API.
Sends nothing else. The key is read from GEMINI_API_KEY, sent as a header, never printed or saved."""
import base64, json, mimetypes, os, re, sys, urllib.error, urllib.request
from urllib.request import urlopen

API = 'https://generativelanguage.googleapis.com/v1beta'
# Plain stable Flash only: no lite, image, tts, live, omni or preview variants.
FLASH = re.compile(r'^models/(gemini-(\d+(?:\.\d+)*)-flash)$')


class Fail(Exception):
    def __init__(self, text, status=None):
        super().__init__(text)
        self.status = status


def call(url, key, body=None):
    headers = {'x-goog-api-key': key, 'Content-Type': 'application/json'}
    data = None if body is None else json.dumps(body).encode()
    try:
        return json.load(urlopen(urllib.request.Request(url, data=data, headers=headers), timeout=300))
    except urllib.error.HTTPError as e:
        raise Fail(f'HTTP {e.code}\n{e.read().decode("utf-8", "replace")}', e.code)
    except (OSError, ValueError) as e:
        raise Fail(f'{type(e).__name__}: {e}')


def flash_models(key):
    found, page = [], ''
    while True:
        d = call(f'{API}/models?pageSize=1000{page}', key)
        for m in d.get('models', []):
            hit = FLASH.match(m['name'])
            if hit and 'generateContent' in m.get('supportedGenerationMethods', []):
                found.append((tuple(map(int, hit[2].split('.'))), hit[1]))
        if not d.get('nextPageToken'):
            break
        page = '&pageToken=' + d['nextPageToken']
    if not found:
        raise Fail('No stable Flash model in the list this key returned.')
    return [name for _, name in sorted(found, reverse=True)]


def file_part(path, key):
    try:
        with open(path, 'rb') as f:
            raw = f.read()
    except OSError as e:
        raise Fail(f'Cannot read {path}: {e.strerror}')
    if key.encode() in raw:
        raise Fail(f'Not sent: {path} contains the API key.')
    name = os.path.basename(path)
    mime = mimetypes.guess_type(path)[0] or ''
    if mime.startswith(('image/', 'audio/', 'video/')) and mime != 'image/svg+xml' or mime == 'application/pdf':
        return {'inline_data': {'mime_type': mime, 'data': base64.b64encode(raw).decode()}}
    try:
        return {'text': f'\n\nFile: {name}\n{raw.decode("utf-8")}'}
    except UnicodeDecodeError:
        raise Fail(f'Cannot send {path}: not text, image, audio, video or PDF.')


def ask(key, question, paths):
    parts = [{'text': question}] + [file_part(p, key) for p in paths]
    skipped = []
    for model in flash_models(key):
        try:
            reply = call(f'{API}/models/{model}:generateContent', key, {'contents': [{'parts': parts}]})
            break
        except Fail as e:
            # Only "this key has no free quota for this model at all" moves on. A used-up limit is an error.
            if e.status == 429 and re.search(r'limit:\s*0(?![\d.])', str(e)):
                skipped.append(model)
                continue
            raise Fail(f'{model}: {e}')
    else:
        raise Fail('No free quota on any Flash model: ' + ', '.join(skipped))

    cand = (reply.get('candidates') or [{}])[0]
    text = ''.join(p.get('text', '') for p in cand.get('content', {}).get('parts', []) if not p.get('thought'))
    reason = cand.get('finishReason')
    if not text:
        raise Fail(f'{model} returned no answer:\n{json.dumps(reply, indent=1)}')

    lines = [f'Gemini ({model}) says:']
    if skipped:
        lines.append(f'(No free quota for the newer {", ".join(skipped)}, so {model} was used.)')
    lines += ['', text]
    if reason and reason != 'STOP':
        lines += ['', f'(Gemini stopped early: {reason}. The answer above may be incomplete.)']
    return '\n'.join(lines)


def main(argv):
    key = os.environ.get('GEMINI_API_KEY', '').strip()
    try:
        if len(argv) % 2 or any(a != '--file' for a in argv[::2]):
            raise Fail('Usage: gemini.py [--file PATH]... with the question on stdin')
        if not key:
            raise Fail('GEMINI_API_KEY is not set.')
        question = sys.stdin.read().strip()
        if not question:
            raise Fail('No question given.')
        print(ask(key, question, argv[1::2]))
        return 0
    except Fail as e:
        msg = str(e)
        if key:
            msg = msg.replace(key, '[key hidden]')
        print('GEMINI CALL FAILED\n' + msg, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
