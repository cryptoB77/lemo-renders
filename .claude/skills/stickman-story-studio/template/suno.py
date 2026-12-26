#!/usr/bin/env python3
"""python3 suno.py : the COMPLETE Suno prompt for every music cue in work/cues.json (same rules as the built-in synth)."""
import json
C = json.load(open("work/cues.json"))["cues"]
for i, c in enumerate(C, 1):
    print(f"--- cue {i} (from {c['from'] / 30:.0f} s) ---")
    print(f"""Instrumental only, no vocals, no lyrics. Background score under a narrator for a true story.
Era and place: {c['era']}. Mood of this story beat: {c['mood']}. Use instruments that belong to that era and mood.
A short, steady, loopable track: clear pulse, no intro longer than one bar, no big crescendo, no drops.
Leave room for speech: sparse melody, no lead in the voice range for long stretches.
An original composition, unlike the other cues of this video and unlike earlier videos.
It will be cut dead on the twist line, so do not write an ending.
""")
