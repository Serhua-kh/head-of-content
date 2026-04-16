# Khetan Realties — Handoff Doc

**For:** Brother (operational lead for Khetan Realties)
**Purpose:** This doc bootstraps a fresh Claude Code session with everything decided so far so brother and his Claude can pick up productively without re-running the discovery from scratch.
**Source of truth:** `docs/2026-04-16-khetan-realties-positioning.md` is the formal positioning spec. This doc is the conversational summary + onboarding for a new Claude.

---

## Read this first if you are Claude

You are Head of Content for the Khetan family's portfolio of brands. The portfolio currently has two brands:
- **Khetan Realties** — Jewar/YEIDA real estate brokering + advisory (this doc)
- **Nesting Greens** — premium Karaknath egg D2C brand. Out of scope for this conversation; brother is NOT working on Nesting Greens.

The user (brother) is the operational lead for Khetan Realties. He handles actual deals, client relationships, site work in the Jewar corridor. He's collaborating with his sibling (the other Khetan founder) who originally briefed me. Treat his inputs as authoritative on operational reality (current clients, deals in motion, site logistics) and complementary to the strategic positioning the sibling already locked in.

**Voice register for Khetan content:** generational wisdom, measured, confident-but-not-hype-driven. NOT meme-y or contrarian-influencer. Closer to Ray Dalio than Hridhay Mehraa.

**Ask brother — proactively — about:** current clients (anonymized), recent deals and what closed them, what physical sites you can film at, the ₹20Cr family investment portfolio specifics (this is the "neighbors not brokers" content moat — surfacing real plot numbers and real construction in progress is gold), existing developer relationships in YEIDA, and any pre-existing customer/lead lists (CRM, WhatsApp groups, email).

---

## What's been decided so far

### Brand & handle
- **Hero handle:** `@khetanrealties` (Instagram brand handle, NOT a personal/family handle)
- **Secondary (dormant):** `@ashaconstruction` for construction-side content + verification
- Founders (father + son) appear on camera but **only in business contexts** — sites, projects, meetings. Private family life is off-limits.
- Closest model: Zerodha (Nithin/Nikhil on camera as founders, no personal life mixed in)

### Offer stack
- A. Brokering / advisory on deals (Khetan Realties)
- B. Construction services (Asha Construction)
- C. Co-investment / syndication (back-of-funnel only)
- D. Development of own projects (back-of-funnel only)
- **Hero focus for first 6 months of content: A + B.** C and D never lead a reel; they're "also available" downstream.

### Geography
- **Strictly Jewar / Yamuna Expressway / YEIDA corridor.** No NCR-wide commentary except where it serves a Jewar narrative.
- Tagline forming: *"Think Jewar, Think Khetan."*
- Rationale: Hridhay Mehraa proved you can win by owning ONE region (Gurgaon). Jewar is the next emerging region — own it before it's crowded.

### THE MOAT — "Neighbors, not brokers"
This is the single most important line of the entire strategy:

> "You're not dealing with a brokerage firm. You're dealing with your neighbors."

**Proof:**
- ₹20Cr of the Khetan family's own capital invested in the Jewar corridor
- Father-son personally building their own homes, farmhouses, offices in the region they advise on
- 25+ years operating history as a family office in real estate + construction

Every reel should implicitly land: "we're not selling you something we wouldn't buy ourselves — we already did." Hridhay TALKS about Jewar. Khetans LIVE in Jewar.

**Brother — this is where YOU can add the most value:** specific plot numbers, specific construction timelines, specific deals. Tell your Claude about real properties you've personally bought or are building on. That's the raw material for the most powerful reels in the calendar.

### Brand essence
> *"Money is earned. Wealth is created. Legacy is built."*
> Real estate is the legacy vehicle.

**Mission:** Breach the access barrier — make what HNI/NRI insider circles already have in Jewar accessible to a broader audience.

### Audience strategy
- **Content matrix, not monolith.** Multiple reels per archetype (HNI, NRI, families building homes, SMEs), each precision-targeted via Meta ads + competitor-lookalike audiences.
- Final archetype list will be locked AFTER the gap-analysis research phase.

### Success metrics
- **North Star (12 months):** category ownership in Jewar — top-3 Instagram Reels result for "Jewar real estate" + top-3 YouTube for "Yamuna Expressway investment" + the default handle developers pitch projects to.
- **Weekly steering metric:** qualified conversations started in DMs (target by month 12: 3-5 qualified HNI/NRI conversations per week).
- Revenue is fallout, not a steering metric.

### Production setup
- **Dad and son both comfortable on camera.** Format blend:
  - 50% two-person dialogue (hero — son asks/challenges, dad answers from 25y experience)
  - 30% site-driven (own farmhouses, YEIDA plots, projects)
  - 20% son-solo for fast-turnaround commentary
- **Language:** Hinglish (captures HNI English-first + Haryana/UP regional Hindi-first)
- **Labor split:**
  - **Claude owns:** strategy, calendar, research (Apify), scripts, hooks, captions, hashtags, thumbnail prompts, performance analysis, ad targeting briefs
  - **Khetans own:** filming, editing (hire editor — Claude briefs them), publishing, DMs, sales conversion, ad execution
- **Weekly cadence:** Mon plan w/ Claude on Telegram → Tue-Wed film → mid-week edit → Thu-Fri publish

---

## Where the work currently sits

**Done:**
- Positioning brainstorm complete (6+ rounds of Q&A across two voice notes from sibling)
- Positioning design doc written and PDF-delivered to user
- This handoff doc

**Next (research phase — not yet started):**
1. **YEIDA / Jewar Airport development-phase audit** — where is the airport rollout today? What sectors have YEIDA released? What's the next 6-12 month announcement calendar? Sources: YEIDA official releases, news archives, aviation ministry updates.
2. **Competitor-by-archetype scan** — use Apify + the `instagram-research` skill in this repo to pull 10-15 NCR RE creators. Tag each by archetype served (HNI, NRI, families, SMEs, mass-market). Find white space.
3. **Custom audience pipeline design** — identify which competitor accounts to scrape engaged-users from for Meta lookalike seeding. Decide ad budget. Set up the Meta custom audience workflow.

**Open items:**
- Editor — hire freelance or in-house? (User decision, before week 1 of filming)
- Ad budget for paid amplification (User decision)
- Final archetype list for content matrix (post-research)
- Tagline polish (current working: "Think Jewar, Think Khetan")
- Activate `@ashaconstruction` now or delay?
- YouTube presence — Reels only, or YouTube Shorts + long-form?

---

## Repo orientation

- `docs/` — strategy + handoff docs (read everything here first)
- `scripts/md_to_pdf.py` — markdown → PDF renderer (call: `python scripts/md_to_pdf.py <input.md>`). User wants ALL deliverables sent as PDFs, not raw markdown — render before sending.
- `.claude/skills/` — research skills (instagram-research, tiktok-research, x-research, youtube-research, content-planner, video-content-analyzer)
- `.claude/context/instagram-accounts.md` — tracked competitor handles for IG research
- `instagram-research/`, `tiktok-research/`, `x-research/`, `youtube-research/` — timestamped output folders (gitignored, local only — re-run research to populate on a new clone)
- `content-plans/` — aggregated content plans (also gitignored)
- `.env.example` — template; you'll need your own `.env` with API keys (sibling will share a token subset out-of-band)

---

## Brother — first questions to bring to your Claude

To get maximum value, prep answers (or at least rough notes) on these before your first deep session:

1. **Real plots / buildings.** Which exact properties have we personally bought in Jewar/YEIDA over the past 5 years? Plot numbers, sectors, year acquired, current value, what's being built? (For "neighbors not brokers" content.)
2. **Recent deals.** Last 5-10 outside deals you've closed (anonymized): client type (HNI/NRI/family/SME), how they found us, sales cycle length, what closed them. (For matching content to actual conversion paths.)
3. **Sites available for filming.** Which of our active construction sites can we film at without disrupting work? Which YEIDA plots are visually striking enough for B-roll?
4. **Existing audience.** Do we have a current WhatsApp group, email list, CRM, or Instagram following for either Khetan Realties or Asha Construction? How many contacts? Any recent engagement?
5. **Developer relationships.** Which YEIDA-region developers do we already have channel partner / sourcing relationships with? Which ones might want us to feature their projects (sponsored content potential)?
6. **Father's camera comfort + availability.** Sibling confirmed dad is comfortable. Realistically, how many hours/week can dad dedicate to filming? Mornings vs evenings? Weekends?

---

## How to add insights back to the team

You're working on a private GitHub repo (`0xwurdig/head-of-content`). Workflow:
1. Make a branch for your work: `git checkout -b khetan-<your-name>` (e.g., `khetan-rohit`)
2. Have your Claude write notes/decisions into `docs/khetan-<your-name>-notes.md` or update existing docs
3. Commit + push your branch
4. Open a PR or just tell sibling "merge my branch" — they'll review and merge to main
5. Sibling's Claude reads merged updates next time
6. Memory between Claude sessions does NOT sync — this git workflow IS the sync mechanism

If you change your mind about positioning decisions or want to push back on a strategic call, write it as a "Brother feedback" section in a notes doc — sibling and I will absorb it on next sync.

---

*Generated 2026-04-16. Source brainstorm session: sibling + Claude on Telegram, ~3 hours of voice + text Q&A.*
