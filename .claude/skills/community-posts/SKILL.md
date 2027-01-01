---
name: community-posts
description: Use for EVERY YouTube community post on any channel, and when packaging or reviewing any video. Turns one video into posts (carousel, picture, quiz, poll) that each show something the thumbnail does not.
---

# Community posts

A post is a piece of content, not an announcement. It gives the viewer something the title, thumbnail and other posts do not show, and it is worth reading even if nobody clicks.

Why (owner 2027-01-01, after the Gimbal Podcast episode with ex-YouTube partner manager Nastia Debowska): "need to provide something different, not just share the video." Our own D.B. Cooper post showed the fault: its picture was the thumbnail cropped to a square and its text announced "New case file is live". The guest's reason: people who already watched are annoyed to see the video pushed again, and everyone else learns nothing new.

## Where it sits
- Runs inside `youtube-video-package`, after title, thumbnail and trailer Shorts are final. Posts are planned together, once, and scheduled at upload.
- THE VIDEO OWNS THE LOOK (owner 2027-01-01): every carousel looks like ITS OWN video, never like a fixed channel template. A viewer who saw the film should recognise it in the feed, and a viewer who saw the post should recognise the film. The film's approved look replaces new references, so `design-studio-lockstep` G1 and G2 are not asked again.
- Older lines in other skills that ask for "the square image" mean the pictures made here.
- `youtube-studio-upload` schedules them. Standing rules still hold: never public before the video, at most one post a day per channel, no Short on a long's day, the post text contains the link.

## Waterfall: one long, the posts we already make
No extra posts or reminders. Each existing slot gets its own job:

| Slot | Format | Job |
|---|---|---|
| Long goes live | Carousel, 5 to 7 slides | One strong thing that did not fit the thumbnail |
| Trailer Short 1 | One picture and one hook | One fact that Short does not tell |
| Trailer Short 2 | Quiz (one right answer) or poll (an opinion) | The viewer takes part before watching |
| Trailer Short 3, if any | One picture or a 3-slide mini carousel | Another leftover |
| Catch-up, the next free day after the last Short | Carousel, 4 to 6 slides | What was left out of the video, or the best viewer theory |
| No long, standalone or automated Short | One picture, quiz or poll | One leftover |

Swap formats when the material fits another one better. Two posts in a row on a channel never share both format and angle.

## Steps

**C1. Collect.** Open the final script, fact sheet with sources, title, thumbnail, trailer Short scripts, titles and covers, pinned comment. Anything missing: get it first.

**C2. Leftovers.** List 8 or more things the title and thumbnail do not show, each with its source. Places to look:
- the number there was no room for
- the document, map, object or timeline itself
- the small human detail
- the thing most people get wrong
- the strongest argument against our own answer
- what happened afterwards
- a comparison that gives scale
- a choice: what would you have done?
- research cut from the script (strongest: it is not in the video at all)

Save the unused ones in `channel-profiles/<slug>-posts.md`. Upload-gap and catch-up posts start from that list.

**C3. Assign.** Write `post-plan.md`, one row per slot:
`slot | date, Cairo | format | angle | fact + source | picture | what title, thumbnail and Shorts already show | why this is different`
Each row has its own angle. Name the video's held payoff above the table. No post gives it away.

**C3b. Take the look from the film.** Before any slide is drawn:
1. Open the film's own render code or project in the repo and draw the slides with it (same board or background, cards, labels, marks, fonts, colours). Film made elsewhere (VirtualVault): use its real frames, its fonts and its colours.
2. Look at 9 or more frames of the PUBLISHED video, muted and paused, and list what makes it recognisable: background, card shape, how words appear, mark colour, one signature scene.
3. Give each slide one of those elements. Slide 1 is the film's strongest recognisable shot, clean of player controls. Real archive pictures go onto the film's own cards.
4. No element the film does not have.

**C4. Write.**
- Slide 1 or the single picture: a photo plus one hook of 8 words or fewer. It must make sense to someone who has never heard of the channel, so it names the subject ("D.B. Cooper's exit", never "His exit").
- Middle slides: one idea each, 20 words or fewer, each making the next one wanted.
- Last slide: closes the small question slide 1 opened, then asks one question. The small answer is in the carousel, never "watch to find out". It is never the video's held payoff. For an unsolved case, give the known facts, then ask.
- No technical detail without its meaning ("flaps at 15 degrees" says nothing to a stranger).
- Post text: first line carries the value or the question. Then 1 to 3 short lines. The link comes last, with a reason that names what the video adds ("The full timeline, minute by minute: LINK"). A trailer Short's post carries two links: the Short first, the long last. A series part also names the next part, as `youtube-video-package` 6g says.
- Banned as opening or main message: "new video is live", "out now", "watch this", "go watch", "don't miss".
- Quiz: up to 4 answers of 80 characters (30 with pictures), one correct, explanation up to 500. Poll: up to 4 options of 65 characters (36 under pictures). The right answer must be in the fact sheet. Most posts are not polls.
- Every post on every channel is worded differently. Never run one carousel on two channels.

**C5. Build.**
- 1:1, 1080x1080 PNG, each under 3.8 MB for our uploader. YouTube allows 10 images of 16 MB; we stop at 7.
- Readable on a phone: words at least 5% of the slide height, strong contrast, main words and subject inside the middle 80% (image posts can also show in the vertical Shorts feed).
- Pictures, free first: real archive pictures (Wikimedia Commons, FBI, National Archives, Library of Congress; read the licence on the file page and credit it on the slide), then unused stills from the film, then cards drawn in code. One real photo or document beats an AI picture, and the archive search often turns up a better leftover than the script: look there before writing the slides. A paid picture needs its dollar price and a yes. Real photos and documents keep their credit; AI pictures are never presented as real evidence.
- Vary the slides: photo, document, map, number. Not seven identical text cards. One line, string or road that runs across every slide edge makes people swipe; build all slides as one wide strip and cut it. It never crosses words.
- Files: `<video-seo-name>-post-<slot>-<angle>-01.png`, `-02.png` and so on.

**C6. Check.** An independent reviewer gets the finished images, texts, `post-plan.md`, the thumbnail and the fact sheet. Any NO is fixed before the owner sees it:
1. Put each first picture beside the thumbnail and Short covers: different subject or moment? A crop or recolour is NO.
2. Cover the link: is it still worth reading?
3. Does it teach or ask something the title does not?
4. Does every claim match its source?
5. Is the held payoff still hidden?
6. Is each post different from the others and from the channel's last 5?
7. Is every slide readable at phone size, in order, without spelling errors?
8. Beside real frames of the film: is every slide clearly the same film?

**C7. Deliver.** In the package: a table (slot, Cairo date and time, format, angle, files), every post text in its own copy box, and the images in order. Rate each post 1-10 with its biggest scroll-past risk and the fix.

**C8. Measure.** In the weekly review open Studio > Analytics > Content > Posts and log in `channel-profiles/<slug>-posts.md`: date, format, angle, post impressions, likes or votes, comments, and subscribers where shown. Also log post impressions as a share of all channel impressions. After 8 posts compare formats and angles against the channel's own median: repeat the top one, drop the bottom one. Before 8, draw no conclusion.

## Shorts feed (optional)
Image posts can also appear in the Shorts feed; views there are listed under Posts, not Shorts. YouTube's own music and stickers need the phone app, so our scheduled posts go out silent, which is fine.

## What is proven and what is not
- From the guest: for one client, posts brought 1 million of 10 million channel impressions; a news channel's posts sometimes came close to its videos. Two examples from one person, not a forecast for our channels.
- Official or press-reported: 10 images, 1:1 suggested, formats and limits above, Posts data in Studio, Shorts feed placement.
- Ours to test: whether posts bring us views or subscribers, and which format wins (C8).
- CAROUSEL UPLOAD WORKS through Claude in Chrome (first done 1 Jan 2027, 7 slides). On the channel's Posts page click Image, then find the two file inputs of the image area. The first one (drop area, accepts several) STARTS the carousel: use it once, for slide 1, because using it again replaces everything. The second one (the add-image button) ADDS a slide after the last: use it for slides 2 to 7, one file per call, and run `find` again after each, because its ref changes every time. Then the text, then the arrow beside Post > Schedule post. The date box starts on tomorrow: set the date, then the time. Read back the date, text, link and number of slides under SCHEDULED.
- TIMING for a post about a video that is already public: schedule it for the channel's next recommended slot, the same day if that slot is still ahead and no other post or long is due that day. Never hold it back for a later day without a reason you can name.
- Not tested yet: links inside a quiz or poll. At first use, try it, read the scheduled post back, and write the result here. If a link does not work there, put it in the first comment.

## Example: D.B. Cooper
Title: Evidence the FBI Couldn't Explain. Thumbnail: the tie clip, NEVER FOUND. Shorts: sewn-shut parachute; money that got wet too late; the chute in a shed. Held payoff: nobody knows who he was or if he lived.

Old post: the tie clip again, "New case file is live". Fails checks 1 and 3.

New carousel (built 1 Jan 2027 with the film's own board code, repo open-case/community-posts/db-cooper-tail-stairs-film-look; the first try in a new navy design was replaced because it did not look like the film), angle "the exit in the tail", with an ending the video does not have:
1. D.B. Cooper's exit was built into the plane. (the film's night jet, stairs circled as at 3:11, labelled as a reconstruction)
2. "Dan Cooper" pays $20 for a one-way seat. (his real ticket, FBI)
3. He gets $200,000 and four parachutes. 35 passengers walk off. (FBI sketch and the film's counter boxes)
4. Flight plan: Mexico City, below 10,000 ft, wheels down, rear stairs down. (the film's paper card, last line circled)
5. 8:13 PM. The tail jumps. He is gone. 11:02 PM, Reno: cabin empty. (the film's rain scene)
6. After the copycats. 1972: the FAA orders a fix. Wind turns this paddle, the stairs stay shut. (real photo on a film card, film year title)
7. The Cooper vane. They never found him. His alias is still on the part. How did he know about the stairs? (sketch beside the part)

Post text:
```text
Hijacker D.B. Cooper's plane had stairs in its tail that could open in mid-air. In 1971, very few passengers knew that.

In 1972, after copycat hijackings, the FAA ordered a part that blocks those stairs in flight. It is named after him.

So how did he know? Pilot, paratrooper, airline worker, or lucky guess?

The whole night, from the $20 ticket to the empty cabin: LINK
```

New quiz for the money Short: "The FBI recorded 10,000 of D.B. Cooper's $20 bills. How many were ever caught being spent?" None (right) / 12 / 290 / More than 1,000. Explanation: "None. The only ransom ever found was $5,800, in a sandbar in 1980."
