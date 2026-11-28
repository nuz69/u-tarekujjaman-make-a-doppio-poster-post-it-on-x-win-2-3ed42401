# STATUS — u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401 ($2) — POSTER READY, NOT SUBMITTED (prepare-only)

## Competition (verified LIVE via API, 28 Nov ~16:30 WIB)
- Slug: `u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401` — "Make a Doppio poster, post it on X, win $2"
- Status: OPEN, publishedAt 2026-11-27T17:00:00Z, deadline **2026-11-29T17:00:00Z (Sun 30 Nov 00:00 WIB)**
- Prize: $2 USDC, winner-takes-all (1st place only). Score = likes + reposts + quotes on the X post, highest wins.
- Entry fee: FREE. Submissions at check: 191.
- Task: original poster/image about Doppio (AI note taker for meetings/classes/calls), posted on X from a public account with the exact required caption + one play code. The post itself is the entry; POST.json in the repo names its URL.

## Poster — READY ✅
- File: `~/workspace/makefun/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/poster.png` (1200×675 PNG, 91,626 B)
- Made in this session with PIL (`make_poster.py` in the same dir — commands run here, so the session transcript shows the making, as the rules require).
- Design: dark plum background, official Doppio logo top-left (rendered from the kit SVG geometry exactly: cream circle + coral circle + peach overlap clipped to the cream circle; on dark bg the #3B2C56 fills are #F3EEE9 per kit rules; "Doppio" in Outfit 700, downloaded from Google Fonts, with the "p" in coral #F0664A), headline "Meetings, noted. In 60+ languages.", soundwave bars, 3 fact columns, coral CTA bar "Try free — 2 hours a month, no card / heydoppio.com".
- Copy uses ONLY the kit's facts (no invented features/prices; MCP not mentioned at all, so it can't be shown as free).

## Exact X post text — READY ✅ (247 chars, in X-POST.txt)
> Bangla + English in one sentence? Doppio keeps up — notes, summary & action items, no bot in your call, audio never stored. AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio makefun-scarf-bamboo-figurine

- Required sponsor string present verbatim ✓ (`AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio`)
- Play code present ✓ — code 0: `makefun-scarf-bamboo-figurine` (fetched via the play-code route with the stored make.fun API key; all 4 codes: 0 scarf-bamboo-figurine, 1 notebook-sled-cherub, 2 paper-tricycle-village, 3 bedrock-trophy-portrait — any one passes).

## What SHE must do (from her phone, X @Coffi789) — BEFORE Sun 30 Nov 00:00 WIB
1. Open X, new post, attach `poster.png` (in this chat from the parent agent — ask for the file).
2. Paste the exact text from X-POST.txt above (247 chars — do not edit the required string or the play code).
3. Post it. Account must stay PUBLIC and the post must stay up until results are out.
4. Send the post link back (Share → Copy link, `https://x.com/Coffi789/status/<id>`).
5. After the link arrives: fill POST.json with it → create GitHub repo → check → submit (transcript bundle must include this session, which made the poster). **Nothing has been submitted yet — no repo created, no submit attempted.**

## Repo skeleton (prepared, not pushed)
- Same dir: `main.ts` (kit starter, copies POST.json to /output), `POST.json` (still placeholder — needs her real post URL), `LICENSE` (MIT), `make_poster.py`, `poster.png`, `X-POST.txt`.
- Note: the post must be made at/after the opening (27 Nov 17:00 UTC) and before the deadline (29 Nov 17:00 UTC) — a post outside the window is refused.
