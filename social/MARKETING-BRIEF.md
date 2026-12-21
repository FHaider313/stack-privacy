# Marketing brief for Furqan's automated social posts

Read by the scheduled tasks that fill the Buffer queue. Keep it current; edit here, not in the task prompts.

## Approval model
Furqan chose **auto-schedule with veto** (Dec 2026): posts are scheduled straight into Buffer at least 2 days ahead, and every run ends by sending him the list (account, date/time, caption first line, image link) so he can delete or change any of them in Buffer. Never use "share now".

## Buffer
- Organisation: `6b159a82e9985ba1f6387ce8` ("My organization"), timezone Europe/London. Free plan: 3 channels, 10 scheduled posts (treat as the limit per channel; if Buffer refuses for a limit, stop adding to that channel).
- Channels:
  - STACK Instagram `@stack_gym_log`: `6b15a9fd5ead0a865d3625fb`
  - SQE Instagram `@sqe1madesimple`: `6b15a8cf5ead0a865d36121a`
  - Furqan's personal LinkedIn: `6b15aa345ead0a865d362bed` (conveyancing carousel guides only; handled by the LinkedIn task)
- Instagram posts: image asset (public URL) + `metadata.instagram = {type: "post", shouldShareToFeed: true}`, `schedulingType: "automatic"`, `mode: "customScheduled"`.
- LinkedIn guides: `assets: [{document: {url, title, thumbnailUrl}}]`.
- Slots: STACK at 19:18, SQE at 19:00, LinkedIn at 08:30 (London). One post per channel per day at most; don't double-book a day that already has a post on that channel.

## Image hosting
Repo `FHaider313/stack-privacy` (GitHub Pages: `https://fhaider313.github.io/stack-privacy/`). Commit as "Furqan Haider" <FHaider313@users.noreply.github.com>, push to `main`, then wait until the URL returns 200 before giving it to Buffer.
- STACK images: `social/stack/`; screenshots Furqan supplies: `social/stack/screenshots/`
- SQE images: `social/sqe/`
- LinkedIn PDFs and covers: `social/linkedin/`
- Post templates: `social/templates/render.py` (see its README). Brands `stack` and `sqe`. It checks overflow and that QR codes scan; fix any warning before using an image.
- Logs: `social/post-log.csv` (every Instagram post scheduled) and `social/linkedin/queued-log.csv` (every LinkedIn guide queued).

## STACK (gym app)
- "STACK: Gym Workout Tracker", Android, Google Play: https://play.google.com/store/apps/details?id=com.furqanhaider.gymapp
- Price: 7-day free trial, then £2.50 once, for life. No subscription.
- **Look and wording (Furqan, 21 Dec 2026):** clean posts made with `social/templates/clean.py`: one solid background colour per post (rotate: #0092CA blue, #FF5A4E coral, #6C5CE7 purple, #14161B black, #E63946 red, #FFC93C yellow, #F4F1EA cream, #2EC4B6 teal, #FF8C42 orange, #1B3A6B navy), the same STACK logo badge, a "<them> vs STACK" comparison (crosses vs ticks), Google Play QR and urgent CTA. Example specs: `social/stack/specs-clean/`. Comparative wording, modelled on how Lyfta (lyfta.app) markets itself: compare STACK with notebooks, spreadsheets, notes apps, memory, online-only apps, subscription apps or "vague goals". Never name a competitor app, and never claim things about other apps that aren't true by definition (e.g. "subscription apps: pay every month" is fine). No invented user numbers, ratings or reviews (Lyfta uses these; we have none to quote).
- **Current focus (Furqan, 21 Dec 2026, until he says otherwise):** New Year / New You and motivation posts. Do NOT mention £2.50 or any price in STACK images or captions for now (image CTA bar: e.g. "Don't wait for 2027. Start free today." before 1 Jan, then "Don't wait. Start free today."). Make the CTA sound urgent (start today, scan the QR, 7-day free trial), but never invent deadlines, "offer ends" or stock claims. Every STACK image carries the Google Play QR (`qr` in the render spec, caption "Scan to get STACK").
- Features: log sets, reps and weights (kg or lb); PBs and 1, 2 and 3 rep maxes; monthly stats; works with no Wi-Fi; paperless.
- Slogans: "LOG YOUR LIFTS. OWN YOUR PROGRESS. IT'S YOU AGAINST YOU." and "LIFT IT. LOG IT. TRACK IT. STACK!" Use the original blue deadlifter logo (`social/brand/stack-logo.png`), dark slate + blue `#0092CA`.
- Post mix: (1) screenshot posts: one real app screenshot from `social/stack/screenshots/` shown in a phone-shaped frame on the STACK template, headline about that feature; (2) motivational posts: short punchy lifting line (consistency, progressive overload, "beat last week"), ending with the app; (3) occasional "how to" (e.g. how to use your 1RM). Never invent reviews, user numbers, ratings or results. If no screenshots exist yet, make motivational and feature posts only.
- Captions: 60–120 words, hook first line, 1 clear CTA ("Try it free for 7 days — link in bio / search STACK: Gym Workout Tracker"), 6–9 hashtags (#gym #workouttracker #gymapp #progressiveoverload #strengthtraining #gymmotivation #ukgym ...).

## SQE1 notes
- Sold as "Furqan Haider – Tools to Confidence" on Payhip: store https://payhip.com/FHLawNotes; **free samples first**: https://payhip.com/b/40No2 (the QR on posts and the @sqe1madesimple bio link point here).
- Products (checked 8 Dec 2026): six modules £29 each, each with a question bank in the SRA single-best-answer style (Business Law and Practice; Dispute Resolution; Public Law and Legal Services; Property Practice and Land Law; Wills, Trusts and Accounts; Criminal Law and Practice); FLK1 Toolkit £69; FLK2 Toolkit £69; Complete Toolkit £89 launch price (was £119), covers everything incl. timed mock papers. Re-check the store page before quoting a price.
- The notes are Furqan's own notes. Source PDFs on his PC: `C:\Users\FHaid\Documents\FHLawNotes-Payhip-PDFs\SQE1-<Module>-Full-Module.pdf` (and `-Question-Bank.pdf`). Never post whole pages or long extracts: 3 short learning points per post, in your own words, faithful to the notes.
- **Current focus (Furqan, 21 Dec 2026, until he says otherwise):** get people ready for the **July 2027 SQE1 sitting** (FLK1 12–16 July 2027, FLK2 19–23 July 2027, per sqe.sra.org.uk/booking/assessment-dates-locations/booking-windows, checked 21 Dec 2026; re-check before quoting, booking dates were still TBC). Use emotional prompts about becoming a solicitor (picture admission day, why you started, the family who'll be there), with a countdown or "start now" angle. Never promise a pass or imply the notes guarantee one.
- Weekly module post: rotate through the six modules in the order above (see `social/post-log.csv` for the last one), "3 things to know about <topic>" on the `sqe` template's `points` block, then the QR to free samples.
- Other SQE posts: exam-technique tips, "what's inside" product posts, value posts (below), question-of-the-week (one SBA-style question from the question bank, answer in the caption).
- **Every SQE caption ends with:** "SQE is a trade mark of the SRA, used under licence. Not affiliated with or endorsed by the SRA or Kaplan." Never use "SQE" in a way that implies official status. The law-society discount code and the affiliate link are for law societies only: never in public posts. Don't promote Stuvia.
- Hashtags: #SQE #SQE1 #FLK1 #FLK2 #lawstudent #UKlaw #futuresolicitor #lawrevision #studygram (+ module tag).

### Value and comparison posts (UK advertising rules apply)
Furqan wants posts showing his notes are good value and help people learn with confidence. CAP Code rules 3.33–3.40 apply to any comparison:
- Compare like with like, or make the difference explicit: his notes are revision notes, not a taught course. Allowed framing: "Taught SQE1 prep courses are listed from thousands of pounds (e.g. BPP SQE1 self-study from £4,200, bpp.com). My complete SQE1 notes set is £89. It's not a course: it's revision notes and mocks you can use on their own or alongside one."
- Every price you quote must be current, checked on the provider's own site in that run, and the source named in the caption.
- No "better than <named provider>", no pass-rate or "guaranteed pass" claims, nothing that knocks a competitor. Say what's distinctive instead: plain English, one person's consistent notes across all six modules, SBA-style question banks, timed mocks, free samples to try first, low price.
- Exam facts (fees, dates) only from sqe.sra.org.uk, checked in that run.
- Never say or imply the notes contain, use, are based on, or combine material from any other provider (Datalaw, Devil's Advocate, College of Legal Practice, ULaw, BPP, BARBRI, QLTS, Kaplan or anyone else). Never use another provider's name or logo as a selling point. The only provider names allowed are in a price comparison as above.
- Author credentials you may use: "written by an LLB and LLM legal professional". The notes are described as his own notes, written in his own words.

## Tone
Confident, friendly, short sentences, no hype words ("revolutionary", "ultimate"). UK spelling.

## STACK screenshot posts (queue)
Real app screenshots are in `social/stack/screenshots/` (status bar cropped; `crops/` holds tighter versions for posts).
Ready-made posts are in `social/stack/screenshot-queue.json` (image, Buffer asset id, alt text, caption, status).
Each STACK top-up: schedule queued items FIRST, oldest first, at the next free 19:18 slots (Buffer allows 10 scheduled posts per channel), then mark them "scheduled" with the date and post id. After the queue is used up, keep roughly 1 in 3 STACK posts as a screenshot post, made with render.py using a file from `screenshots/` and only describing features visible in it.

## Buffer features to use (Dec 2026)
- Instagram carousels of up to 20 items. Use them: carousels usually get more saves and reach than single images. Every slide must have the same size (1080x1440). Queue items with "type": "carousel" list their slides in "images"; upload each with upload_asset and attach all in order.
- SQE: once a week, turn that week's module points into a 5-7 slide carousel (cover, 3-5 point slides, free-samples slide with the QR). Points must be short and in your own words; never copy pages from the notes.
- STACK: about once a fortnight, a carousel (app tour, a how-to in steps, or several PB/feature screens).
- Direct file uploads from the workspace (upload_asset with "file") need uploads.buffer.com allowed in Claude's network settings. Until that's allowed, keep uploading by public URL from GitHub Pages.

## Lessons from Instagram insights (12 Nov - 11 Dec 2026)
- Lead with a concrete moment or one useful rule, not the slogan. Don't open two posts in a row with the same line. "Log your lifts. Own your progress" and the price go at the END, as a sign-off.
- Every post gives a reason to SAVE (one usable rule, method or checklist) or to REPLY: end STACK posts with a real training question ("Which lift are you trying to beat this week?") and SQE posts with a question or "comment your answer".
- Show the product: aim each week for 1 carousel and, once screen recordings exist in social/stack/recordings/ or social/sqe/recordings/, 1 Reel per account. Judge after 7 days on Views, Saves, Profile visits and Bio link taps, not Likes.
- Never claim Furqan "has sat the exams" unless the brief says so. Use "written by an LLB and LLM legal professional".
