# TikTok posts

Made with `templates/tiktok.py`, which reuses the Instagram templates in `render.py` at TikTok's 1080x1920 size.
It keeps text and QR codes above the bottom ~360px, where TikTok's caption and buttons sit, and checks every QR scans.

    cd social/templates
    python3 tiktok.py ../tiktok/specs/<spec>.json ../tiktok/<stack|sqe>

A spec with `"video"` also builds an MP4 (each slide held for its `seconds`, with fades). Without it you get photo-carousel slides.
Videos have no sound: add a sound in the TikTok app when posting.

## Ready to post

### STACK: "Beat last week" video (15.5s, 5 scenes)
File: `stack/2026-12-stack-beat-last-week.mp4` (frames: `stack/2026-12-stack-beat-last-week-01.png` to `-05.png`)

Caption:

    Beat last week. Every week. 💪

    Repeat last week's session in one tap, log the set and STACK flags new PBs live, then see your whole month. Works with no Wi-Fi.

    Which lift are you trying to beat this week? 👇

    7 days free, then £2.50 once, for life. No subscription. Search "STACK: Gym Workout Tracker" on Google Play or scan the QR at the end.

    #gymtok #gym #workouttracker #progressiveoverload #ukgym

### SQE: "Judicial review deadlines" photo carousel (5 slides)
Files: `sqe/2026-12-sqe-jr-deadlines-01.png` to `-05.png` (post in that order)

Caption:

    Judicial review deadlines: 3 rules for SQE1 Public Law 📚 Swipe through, then save it for revision.

    Which one would have caught you out? Comment 1, 2 or 3 👇

    Free sample notes: scan the QR on the last slide.

    SQE is a trade mark of the SRA, used under licence. Not affiliated with or endorsed by the SRA or Kaplan.

    #SQE1 #lawtok #lawstudent #futuresolicitor #studytok
