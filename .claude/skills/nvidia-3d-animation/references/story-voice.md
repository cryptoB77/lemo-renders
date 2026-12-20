---
name: story-voice
description: Voiceover handling for Stick Story - trimming, offline Kokoro TTS, pocketsphinx word alignment, and anchoring actions/SFX to word frames.
---
- Voice drives everything: `frame = round(word.start * 30)`; actions start ON their word, glides start 0.3-0.5 s before the word
  that needs the new place, freezes start on the key word and last 0.8-1.0 s.
- Trim long pauses only (`voice/trim.py`). Align the trimmed file (`voice/align.py`), spoken text only.
- Self-voicing: `voice/tts_kokoro.py 01-assets/tts script_spoken.txt out/tts <voice> 1.05-1.1`; voices am_michael (warm US male),
  am_adam, bm_george (UK male), af_heart / af_bella (US female), bf_emma (UK female). Tell the viewer it is an AI voice.
- Unknown words → `spoken.json`. If pocketsphinx is unavailable, distribute words across speech segments between silences
  (proportional to letters) and tell the viewer sync is approximate.
- Never claim to hear the result; the viewer judges voice and SFX levels.
