<!-- Our own frame-by-frame dissection of the channel's real videos (REAS checklist). Not from the library. -->

# Dissection: Miko (@MikoIf, 103K subs) "What If You ..." longs

Method: REAS checklist (references/reas-prompt.md) run on 3 reference openings (first 75 s each, 480x270 source, 4 fps contact sheets for the first 10 s plus 1 frame per 2 s for the whole 75 s). Measured with ffmpeg: cut counts, loudness. Everything below marked (seen) was seen in frames; (measured) came from ffmpeg; (not measured) means I did not measure it and the owner must not rely on it.
Reference videos (study only, never copy): youtube.com/watch?v=i6uMvou3VYI (1,000-lb weights, 14:52, 8.2M), JjM6StimdM4 (100x gravity, 18:54, 4.8M), P9yzb1hOcPo (100 years of training in 1 day, 15:03, 2.8M).

## Format (corrects the video's "Shorts" framing)
- The channel is LONG-FORM, 16:9, 10-19 min typical (channel average about 38 min because of sleep compilations). Top videos 14-19 min. (seen on the channel page)
- Title shape: "What If You <extreme absurd premise>?" with one capital-letter emphasis word on some ("INFINITE", "EVERY", "STRENGTH"). The premise is a number plus a body or power change: "1,000-Pound Weights for 10 Years", "100x Gravity", "100 YEARS of Training in 1 Day".
- The video's 15 s demo is only a sample; the skill supports a long (default) and a trailer Short mode.

## Characters (seen)
- Hero ("You"): small round white head, one curl of hair, dot eyes at distance but FULL eyes with irises, lashes, tears, blush and a gritted-teeth mouth on close-ups, expressive eyebrows and sweat marks, thin ink outline, lilac-white shading. Body slim. The outfit changes per video (mustard vest with straps and wrist bands in one, a grey top in another, a yellow hoodie with a badge in a third); do not treat any one outfit as the rule. The head scales hugely in close-ups (face fills frame) for jokes.
- Foil/giant: big bearded muscular man, red-orange pompadour, navy singlet, yellow wrist tape, a warm painted-cel finish with soft gradient shading; he is the "impossible" figure the hero must face.
- Crowd and bystanders: painted figures WITH drawn faces (seen on the bus scene and the athletes), umbrellas/jackets. Also a haloed white-suit superhero 'villain' figure in the gravity video.
- Type: 2D cel-shaded characters with ink outlines drawn over painted 3D-looking sets (the sets read as paintings with perspective; the characters read 2D). Not blocky, not Roblox.

## Environment (seen)
- Painted stadium/track, brick school building, grass with sun beams and light shafts; later rainy dusk with blue-grey haze and yellow lamps; night city rooftops, a dark city grid, a control room with monitors (100x gravity video).
- Light grade changes with story beat: bright saturated daylight in the hook; warm sunset when the hero trains; cold navy for danger.
- In-world graphics: a scoreboard ("FINALS: 21 DAYS"), a stopwatch ("41"), a reaction timer ("REACTION 0.110"), a G-force dial reading 100 G, a "VILLAIN 100 G" phone card, a speed readout "200 KM/H", a news-broadcast frame ("LIVE" corner tag), a "RUN 24:00:00" timer, "YESTERDAY" text, a bus number "4417", small corner logos. Text lives inside the world, not as overlays.

## Camera and editing (measured + seen)
- Cuts: 55 and 56 in the first 75 s of two videos, 86 in the third (measured at scene threshold 0.25): 0.73, 0.75 and 1.15 cuts per second (55/75, 56/75, 86/75): range 0.73-1.15. A shot rarely holds over 1.5 s except the final beat of a joke.
- Moves: extreme close-ups, whip pans with motion blur, speed-line radial smears, camera slams on impacts, slow push-ins on faces, top-down shots on crowds, dutch angles in danger.
- Impact vocabulary: white speed lines, debris and dust puffs, a yellow flash, frozen reaction face, a black frame on some hits (weakly supported: only 0, 0 and 1 black frames were detected in the three clips).

## Story and script (seen; not word-measured)
- Cold open on the hardest image: the impossible object in extreme close-up, then the person using it, then the "you" cut-in. The three clips start on the hook shot at 0 s (the full video's packaging was not examined).
- Second person. The hero is underestimated, then escalates: each stage adds a number (days, kg, G, km/h) shown in-world. A rival or "giant" mocks, hero survives, payoff reveal.
- Pacing not measured in words/s (no speech-to-text in the workspace). Unmeasured starting range for the voice: 2.4-3.0 words/s (an estimate, not measured on the references); the generated voice is the clock.

## Sound (measured)
- Integrated loudness -14.2 to -14.4 LUFS on all three, which matches our -14 rule.
- Sound: heavy impact hits on cuts, whoosh on whips, low music bed, ambience per scene (crowd, rain). (heard-by-structure; not isolated)

## How it is made (inference, flagged)
- The look is consistent with hand-drawn or AI-generated key art animated frame by frame with 2.5D camera moves. I could not verify the real pipeline; do not claim it.
- Our routes, in order of fidelity: (A) kie.ai stills for character and set sheets, then Seedance or Veo clips for action beats, edited in code with in-world text (paid, priced first); (B) 2.5D parallax of painted stills with HyperFrames (still-to-film) and code-drawn in-world graphics (free after the stills); (C) code-only (three.js toon outline) will NOT match this look; say so plainly.
- Mixamo is not useful here (characters are 2D cel), except for motion reference.

## Replication checklist (the reviewer scores 0-10 each; evidence frames side by side)
1 Hero design (round head, curl, outline) 2 Giant design 3 Painted set quality 4 Cut rate 0.73-1.15/s 5 In-world text 6 Impact frames 7 Light grade per beat 8 Cold open hook 9 Number escalation 10 Loudness -14 LUFS.
