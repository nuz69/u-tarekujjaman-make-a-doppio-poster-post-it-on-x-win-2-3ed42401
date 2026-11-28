# Make a Doppio Poster — make.fun Bounty Entry

- **Bounty:** [Make a Doppio poster, post it on X, win $2](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
- **Slug:** `u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401`
- **X Post:** [https://x.com/Coffi789/status/2126621507426410888](https://x.com/Coffi789/status/2126621507426410888)
- **Prize:** $2 USDC (winner-takes-all)

[![Competition Badge](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![Rank Badge](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/nuz69/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)
[![Reward Badge](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/nuz69/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

## What is this poster and why?
This entry features a professionally designed 1200x675 PNG poster for **Doppio** (AI note taker for meetings, calls, and classes in 60+ languages with no bot joining and audio never stored). 

### Design Rationale & Brief Compliance
- **Official Logo:** Rendered precisely from the kit's SVG geometry (cream circle `#F3EEE9`, coral circle `#F0664A`, and peach overlap `#F4A47E` clipped to the cream circle on a deep plum dark background).
- **Typography:** Uses Google Font **Outfit 700** for clean, modern branding with the letter "p" in coral.
- **Copy & Facts:** Strictly adheres to kit facts only (no invented features or pricing). MCP is not mentioned as free. Free tier is clearly stated: "Try free — 2 hours a month, no card".
- **Visuals:** Features soundwave visualization bars and structured fact columns highlighting "No bot joins", "60+ languages (even Bangla + English mid-sentence)", and "Audio never stored".

## Verification Evidence
- **Poster PNG:** Deterministically generated via `python3 make_poster.py`.
  - Dimensions: `1200x675`
  - SHA-256 before & after regeneration: `2b384ac8ec11a6f7caea4908d689c25c83ac99076d1027eb481c8a71f0027ab8` (Identical)
- **Live X Post:** Verified via FxTwitter API at [https://x.com/Coffi789/status/2126621507426410888](https://x.com/Coffi789/status/2126621507426410888)
  - Account: Public account `@Coffi789`
  - Timestamp: `28 Nov 2026 10:17 UTC` (inside competition window)
  - Content: Exact required sponsor string (`AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio`) + play code `makefun-scarf-bamboo-figurine`
  - Attachment: Attached photo `1200x675` matching `poster.png`.
- **Program Verification (`main.ts`):**
  - Tested from `/tmp` with `MAKEFUN_BOT_DIR` pointing to repository root and `MAKEFUN_OUTPUT_DIR` pointing to a fresh output directory.
  - Result: Exit code `0`, output `POST.json` is byte-identical to repository's `POST.json`.

## How to run `main.ts`
To verify the entry program locally:
```bash
mkdir -p out
MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License
MIT License. See [LICENSE](LICENSE).
