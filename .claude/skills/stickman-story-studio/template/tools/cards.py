#!/usr/bin/env python3
"""On-screen text per shot, pulled from PLAN.md's action column, with where the card sits.

The four Illuminated Manuscript cards (shots 12, 16, 27, 40) and the two Shotcraft count-ups
(136, 168) are NOT here: they are standalone inserts, built and watched separately, then dropped
over their frames with insert.py. story.js renders the plain set under them.
"""
# r2e: 16 and 27 are no longer locked cards - they are in-engine shots now (INSERT-PLAN.md). They
# only re-read the line the narrator was already speaking, and between them they held 133 frames of
# the pilot minute at a measured 0.009 px/frame. 12, 136 and 168 stay: those are the chapter and
# information inserts the owner wants kept. 40 goes into the roll-out plan, not this minute.
INSERT_SHOTS = {12, 40, 136, 168}

# shot -> (lines, place) ; place: "slate" (set B board), or an (x,y,z,w,h) card in another set
CARDS = {
    # ROUND 3 (Bassem, web chat): shot 202 showed a figure and a chalk stroke with no word at all.
    202: (["STEPHEN"], "float"),
      9: (["A DEAD MAN", "ON TRIAL"], "slate"),
    # 10 REMOVED (r2c section 5, owner's note): shot 9 already says "A DEAD MAN ON TRIAL" and this
    # card said "TRIAL / A DEAD JUDGE" over the very next line - the same idea twice in 4 seconds,
    # and it does not match its OWN narration ("in a courtroom? And why did it cost"). The shot keeps
    # its chalk animation and the macro on the chalk tip, so it is a picture, not a bare plate.
    # 13 REMOVED (r2c section 5, owner's note): the narrator SAYS "Three facts about the dead man
    # first" over this shot, so the card only re-read the line. The picture is the walking figure and
    # the three chalk lines that appear in turn, which is the information the words cannot carry.
     58: (["BONIFACE VI", "15 DAYS"], "slate"),
     59: (["MILK", "DAY 16"], "float"),   # the gag needs BOTH: milk lasts longer than day 16
     62: (["DISPUTED", "VI or VII"], "float"),
     78: (["PERJURY"], (0.0, 1.30, -4.60, 1.5, 0.75)),          # L: the charge sheet
     81: (["ILLEGAL"], (0.0, 1.70, -6.90, 1.3, 0.65)),          # L: tag on the throne
    101: (["RE-ORDAIN", "EVERY PRIEST"], "float"),
    105: (["NOT A PRIEST"], "float"),
    113: (["SYNODUS", "HORRENDA"], "slate"),   # 16 chars on one line read 7.5% of frame height
    114: (["THE HORRIBLE", "SYNOD"], "float"),
    117: (["ONE WORD:", "HORRIBLE"], "slate"),
    127: (["W. MONROE"], (0.0, 1.05, -294.0, 1.1, 0.7)),        # T: the book cover
    144: (["THE END"], "slate"),
    145: (["THE END"], "slate"),
    147: (["SERGIUS III"], (2.2, 1.90, -5.40, 1.9, 0.6)),       # L: his name chalks in
    154: (["THE TRIAL"], (300.3, 0.95, -0.30, 1.0, 0.45)),      # P: the stamp beside it says CANCELLED
    173: (["THE DEAD MAN"], "float"),   # the stamp beside it says GUILTY
    180: (["LATER WRITERS"], "float"),
    181: (["LIUTPRAND", "950s"], "float"),
    186: (["FOUR THEORIES", "1  2  3  4"], "slate"),
    197: (["NO BODY", "NO TOMB"], "float"),
    200: (["? ? ?"], "slate"),
    209: (["NEVER A", "RIGHTFUL POPE"], "float"),
    211: (["NEVER TRUE", "NEVER RIGHTFUL"], "slate"),   # 21 chars read 4.6% of frame height
    215: (["1303", "1311"], "float"),
    217: (["THE CASE"], (0.0, 1.15, -4.40, 1.2, 0.55)),         # L: the stamp beside it says CLOSED
    219: (["897  1000  1100", "1200   1303"], "slate"),
    221: (["WHY?"], "slate"),
    230: (["ODDLY TRUE", "STORIES"], "slate"),
    231: (["NEXT TIME:", "ANOTHER TRIAL"], "slate"),
    233: (["THE RECEIPT"], "slate"),    # the stamp beside it says HANGED
}
SLATE = (-600.0, 2.15, -3.70, 5.4, 1.8)     # x, y, z, w, h -- inset on the 7.4 m slate, so the
                                            # board frame always shows around the words

# ---------------------------------------------------------------- 2026-12-23 reviewer round
# New cards for shots the independent reviewer found with nothing in frame but drifting dust
# (its item c), and for shots whose named subject is a chalk PORTRAIT, not the person.
CARDS.update({
    104: (["EVERY CHURCH", "? ? ?"], "float"),
    172: (["THINK HOW", "STRANGE THIS IS"], "slate"),
    190: (["THEORY ONE"], "float"),
    # ROUND 3: adding the STEPHEN card the web chat asked for on 202 made 200-203 four slate/card
    # shots in a row, against the limit of two. 202 is the one Bassem asked for and 200 is a set-B
    # slate, so 201 gives up its card: its "897 to 1303" is restated by 203's "1303" two shots later,
    # and 201 still carries the timeline arrow and a figure.
    203: (["1303"], "float"),
    222: (["NOT FORMOSUS", "STEPHEN"], "float"),
    232: (["A PIG", "ON TRIAL"], "slate"),
    116: (["SHORTER", "FAIRER"], "float"),   # the review card had no words on it
    167: (["1 2 3 4", "5 6 7 8"], "float"),  # the tally of popes was a blank board
})

# A word printed ON the red stamp block. Without it the stamp renders as a wordless red rectangle,
# which is what shots 217 and 233 (the film's LAST frame) actually showed on the sheet.
STAMP_WORD = {
     22: "NO",        143: "NO TRIAL", 80: "NO",      115: "HORRIBLE", 
    154: "CANCELLED", 173: "GUILTY", 174: "GUILTY", 190: "?",        210: "X",
    217: "CLOSED",    233: "HANGED",
}

# The action column names a chalk PORTRAIT of these people, not the people themselves. Placing the
# character turned the shot into a face close-up with a blank board behind it.
# 232's clerk is part of a CHALK DRAWING ("a pig behind bars and a clerk with a quill"), not a body.
PORTRAIT_SHOTS = {11, 119, 173, 202, 221, 222, 232}

# Single-word cards the plan says are "written large": a bigger share of the frame. Only 221, whose
# action column literally says "written large"; on the others the oversized word crowded the prop
# that lands beside it out of the frame.
BIG_CARDS = {221}
