# T7c, Prompt 5 (animal camera), 2026-12-26

Still: `stills/8-prompt5-animal-camera.png` (frame 106, mid-run) + `-wide`. Strip: `stills/8-prompt5-strip.png`,
frames 30, 96, 143, 160, 170, 172, 190, 228 (top row then bottom row), 270x480 each.

## What the prompt asked, and where it is
- It breathes: the view rises and falls 1.2 mm about once a second, all film long (`camera.py`).
- It stops to look: the run now ends at 4.62 s; until the leap at 5.05 s the head is still and glances right-down,
  then left-down (strip frame 143).
- It shakes on landing: a dip and a short pitch, roll and yaw shake from 5.62 s (strip frames 170, 172).
- It is a little late when the body turns: the gaze follows 0.085 s behind after the landing.
- Motion blur: shutter 0.42 of a frame, on camera, paws and everything else.
- Only near things in focus: focus is held at 12 cm or closer, with a 1.6 mm pupil.

## Fixed during this gate
The first strip was a smear: the lens opening was 5 times too wide (Blender sizes a fisheye's opening from a 50 mm
lens, not from our 17 mm). Set to f/32 and rendered again.

## Honest faults for the reviewer (T7d)
1. Mid-run frames (still 8, strip frame 96) are very blurred: the branch passes 6 cm under the eye at about 1.5 m/s.
   Right for a frozen frame, but it must be judged in motion. If too much, the shutter goes down (0.42 -> about 0.25).
2. At the landing the upper arms, 2-3 cm from the lens, are out of focus; fallen leaves a hand away are sharp.
3. The far forest is only slightly soft, not strongly blurred.

Time: 396 s for one 540x960 picture at 32 samples with motion blur and lens blur (about 6.6 minutes a frame).
For T8: 240 frames in 20 slices = 12 frames a slice, about 80 minutes a slice on this machine's speed.
