# Webbo: handoff notes

Everything needed to keep working on the Webbo site in a new chat.

## Where things live

| What | Where |
|---|---|
| Live site | https://webbostudioz.github.io (this repo, branch `main`, GitHub Pages) |
| Design canvas | Claude artifact "Webbo · Homepage", https://claude.ai/artifact/Lumaic1dWF31NfBMEme8w1 (shared publicly) |
| Canvas source files | `_source/canvas/` (copies of the canvas `project/` files) |
| Build scripts | `_source/build/` |
| Live site preview in Claude | Artifact "Webbo · live site preview", https://claude.ai/artifact/Ea9B113hgr2TnrENZvAwuQ (a copy of the built site; after each deploy, republish it from the built files with links between pages made relative) |

## How the site is built

The canvas boards are written in the canvas "DC" format (`*.dc.html`: `<x-dc>`, `<helmet>`, `{{holes}}`, `sc-for` / `sc-if`, a `class Component extends DCLogic` script).
`build.py` turns them into plain pages that run on `assets/dc-lite.js` (a small renderer written for this site):

- `index.html`: `HomePhone.dc.html` on phones (max-width 767px), `Main.dc.html` on desktop. Both share one script, so **any homepage logic change must be made in both files**.
- `osthir/`: `DemoShopPhone` / `DemoShop`.
- `moyna/`: `DemoCafePhone` / `DemoCafe`.
- `legal.py` writes `terms/`, `privacy/` and `copyright/` (EN / বাংলা).
- `heroes.py` generates the hero idea boards (`HeroBurst`, `HeroForge`, `HeroCombo`, `HeroScroll`, `HeroType`, `HeroHole`).

Images: the canvas uses uploaded `/_blob/<id>` images. `build.py` maps each id to a file in `assets/img/` (see `BLOB` at the top of `build.py`).

## Deploy steps (in a Claude session)

1. Clone this repo. Copy `_source/canvas/*` to `/home/claude/webbo-canvas/project/` and `_source/build/*` to `/home/claude/webbo-build/`. Copy the repo's `assets/` to `/home/claude/webbo-site/assets/`.
2. Edit the `.dc.html` files, then run `python3 build.py` and `python3 legal.py` (they write to `/home/claude/webbo-site/`).
3. Copy `/home/claude/webbo-site/` over the repo (keep `.git`, `_source`, `.nojekyll`, `README.md`), commit and push.
4. Publish the changed `.dc.html` files to the canvas artifact too, so the canvas and the live site match. The artifact is shared publicly, so republishing needs `shared_live: "public"`.

## Effects library: React Bits

The owner wants React Bits (https://github.com/DavidHDev/react-bits, https://reactbits.dev) used as a source of effects.
In a new chat, clone it read-only (`git clone --depth 1 https://github.com/DavidHDev/react-bits`); components are in `src/content/` (Animations, Backgrounds, Components, Micro, TextAnimations).
This site is plain HTML/JS, not React, so effects are rebuilt in the DC / dc-lite setup rather than installed. License: MIT + Commons Clause (free to use in sites, including client sites; do not resell the components themselves).

## Background (chosen direction: calm mix)

`MainCalm.dc.html` / `PhoneCalm.dc.html` (made by `bgmock.py`): React Bits Grainient + Dark Veil, ported to plain WebGL2, fixed behind the whole page, no page-wide bands or lines.
The background picks a level per device and never touches the page's own animations: high (desktop, both layers, 60fps), mid (phones, both layers, 0.7 resolution, 30fps), low (weak devices: only Grainient, 0.5 resolution, 24fps), still (reduce motion or data saver: one frame). It steps itself down every 2.5 s if frames are being missed, pauses while the tab is hidden, and falls back to a CSS gradient without WebGL2.

## Homepage pipeline (since 7 Dec 2026)

`_source/orig/` holds the homepage before the new hero and background. Rebuild in this order:
1. `python3 bgmock.py` reads `orig/Main.dc.html` and `orig/HomePhone.dc.html` and writes `MainCalm.dc.html` / `PhoneCalm.dc.html` (calm background, no page-wide bands).
2. `python3 hero_live.py` takes those and writes the real `Main.dc.html` / `HomePhone.dc.html` with the black hole hero (classes prefixed `hh-`).
3. `python3 work_alt.py` (Work section), then `python3 intro_logo.py` (the logo comes out of the blast: intro E, letters "thrown") and `python3 blackhole.py` (the real WebGL black hole: lime gas, supernova blast, "reveal" sky).
4. Then `build.py`, `legal.py`, copy, commit, push as usual.
To change a normal section, edit the files in `orig/` and rerun 1–3. The intro plays only on a visitor's first visit (`localStorage` key `webbo-intro-seen`) and reduce motion skips it; clicks, taps, scrolling and keys do NOT skip it (the page holds at the top until the hero has landed, about 6.8 s). On phones the hero fits its content (no fixed height).
Previews of the options: `introprev.py` (intro A–E) and `bhprev.py` (hole colour, letter style, blast, sky).
Careful when copying the built site into this repo: `/home/claude/webbo-site/` may contain an old unrelated `.git`; always exclude `.git`, `README.md` and `.nojekyll`.

## Rules the owner set

- Brand: dark `#09090B`, lime `#C8FF3D`, Space Grotesk + Inter (+ Hind Siliguri for Bangla). EN / বাংলা everywhere.
- No prices on the site. No personal identity. The creator client is shown only as "Creator portfolio · private client"; never use the client's name.
- Contact: WhatsApp 01998076384 (wa.me/8801998076384), webbostudioz@yahoo.com.
- 10–15 days on average; payment by official methods with a written agreement; client owns the site after full payment, Webbo keeps its reusable tools.
- 3 rounds of changes + 1 month of free fixes. After that, free support ends and all work is paid, quoted before starting (in the Terms).
- Honest wording: OSTHIR and Moyna are labelled concept demos; "No tracking or ad cookies" (not "no cookies"); no "unhackable" promises.
- Work step by step, show visuals, check everything before saying it is done.

## Current status (7 December 2026)

- Live: homepage (desktop + phone, EN/BN) with the black hole intro (first visit only), calm Grainient + Dark Veil background with device tiers, demos, Terms / Privacy / Copyright, mockup form that opens WhatsApp prefilled.
- Hero: rotating business word (shop / restaurant / event / channel), Rubber Segment picker, Star Border + Click Spark on the main button, smooth animated jumps for every in-page link.
- Hero corner cards use the "Spotlight Card" design (C4): dark frame, live scrolling screenshot, name built in, lime edge that follows the mouse (drifts on its own on phones). The event card shows The No Outsiders ticket page (main.html) with the bKash / Nagad numbers masked in the screenshot.
- The strip under the hero is a Logo Loop (React Bits): lime icons + labels, pauses on hover.
- Demos are plain hand-built pages, not canvas boards: `_source/demos/osthir/` (OSTHIR "Try the Look" runway shop, built from the owner's runway brief and rebranded: no Nike items, products cut from the models' own outfits, Taka prices, local demo bag; generated by `_source/demos/osthir-src/gen.py` from `style.css` + `app.js`; images live in `osthir/img/`) and `_source/demos/nasta/` (Nasta Bowls, a made-up fruit bowl café: split-word bowl slider, built from the owner's "Berrywell" brief with its own fonts and product sheet in `nasta/assets/`). `build.py` copies them into the site. `/moyna/` and `/kaash/` redirect to `/nasta/`. `_source/demos/kaash/` (restaurant, EN/BN) is kept but not on the site. Homepage previews: `assets/img/{osthir,nasta}-{desk,mob}.mp4` are seamless video loops (H.264, about 0.5 MB each) with `*-poster.jpg` stills; only the project on show plays, and only while the Work section is on screen (animated WebP was dropped: it lagged). `tno-tix-*.jpg` are stills.
- Posters: canvas page "Posters" (3 posters x story 9:16 + square 1:1, animated) from `posters.py`; stills and 8 s videos are rendered with `/home/claude/posters/shoot.py`.
- Logo ideas: canvas page "Logo ideas" (7 options, outlined from Space Grotesk Bold by `logos.py`); plain SVGs in `_source/logos/`. Not chosen yet.
- Waiting on the owner: logo pick; registered business name / trade licence for the legal pages; maybe a client agreement template.

## Brand (7 Dec 2026)
- Logo: **N5 · Switch** ("webb" + a lime switch turned on). Drawn in `_source/build/logos2.py` (`N5`, `N5_icon`); files in `_source/brand/` (SVG lockups on dark/light/lime, icon, favicon, link preview `og.png`, apple-touch-icon).
- Site head: title "Webbo — Web Design & Development Studio", professional description, Open Graph + Twitter tags pointing to `assets/og.png` (made by `_source/brand/make_og.py`).
- Posters use the Switch logo and show the current demos (OSTHIR runway shop, Nasta café).

## Work section (8 Dec 2026)
- Live: header **H3 · Centered** ("● OUR WORK", "Selected **work**", one-line intro, lime pill filter with counts) and layout **6 · Showcase** (project tabs on the left that move on every 6s while the section is on screen and pause on hover; laptop + phone mockups on the right; phone: pill tabs + mockups + details).
- Built by `_source/build/work_alt.py`, run after `hero_live.py` (order: bgmock → hero_live → work_alt → build → legal). `WV`/`WH` pick the layout/header; `PRUNE = False` keeps all options (Bento, Stack, Index, Gallery, Panels, headers H1–H3) for a preview with the `webbo-wv` / `webbo-wh` events.
- Desktop page wrapper now uses `overflow: hidden; overflow: clip` so sticky elements work.

## Intro (8 Dec 2026)
- The black hole is a real-time WebGL render (`blackhole.py`): light is bent around the hole, so the gas disk wraps over and under a perfect circular shadow with a thin ring of light; the near side is brighter; stars bend around it. It forms naturally (a speck that grows, wisps of gas that thicken into the disk), spins with orbiting hot spots, swells as the cards fall in, then collapses.
- Blast: supernova (white-hot point, lens-flare streak, thin shock ring, debris); the shock ring wipes the dark sky away to reveal the page.
- Then the blast writes the logo: "w e b b" are thrown out one by one with a lime glow, the switch pops in as the "o" and flicks on, and the logo glides into the menu while the headline lands.
- Without WebGL the old drawn hole is used. Slow devices drop resolution automatically.

- Work section list styles: `work_alt.py` has `WL` (0 current, 1 Index, 2 Cards, 3 Case study — live); `wlprev.py` builds a preview of all four. The state key is `wkLs` (the page already uses `wl` for the language).

## Business system slide (9 Dec 2026)
- The old 5-tab Business system demo and the Promises ("why") section are gone. Business system is now one slide: animated headline + the "Order lands" card (live sales odometer, chart, website/counter split) beside a phone lock screen with order and low-stock alerts. EN / বাংলা.
- Built by `_source/build/biz_slim.py` (reads `bz_island.js`), run after `blackhole.py` and before `build.py` (order: bgmock, hero_live, work_alt, intro_logo, blackhole, **biz_slim**, build, legal). Idempotent.
- The card lives in a Shadow DOM island (`#bzHost`) because the page renderer re-patches children on every render; `bzSync` / `bzMount` are methods on the page class (both Main and HomePhone), language is passed in from `renderVals`.
- The security section ("Built safe from day one") stays; the owner wants to rework it next.

## New hero wording (10 Dec 2026)
- The site is no longer web-design only (websites, software, social media, events). Hero: eyebrow "Digital studio · Dhaka", headline "Need [a website / software / social media / an event team]? We'll handle it." (বাংলা: "[ওয়েবসাইট / সফটওয়্যার / সোশ্যাল মিডিয়া / ইভেন্ট টিম] দরকার? আমরা সামলে নেব।"), buttons "Tell us what you need" and "See our work", ticks "Websites · Software · Social & events".
- The shop / café / event / creator picker is gone. The word cycles every 3.6 s; the old word rolls up and fades while the new one rolls in and the lime box eases to the new width (Shadow DOM island `#hh-rhost`, `hhWordSync` / `hhWordMount` in `hero_live.py`).
- Buttons: fill rises from the bottom and the label slides to a new one on hover ("It's free to ask", "Worth a scroll"). The `.hh-bx` / `.hh-bt` / `.hh-bf` classes in `hero_live.py`.
- `intro_logo.py` now expects 7 timed reveals (was 8, the picker is gone).
- The four corner cards were already removed (the logo comes out of the blast), so there was nothing to relabel.
- Still website-biased and to do next: services list, process, FAQ, terms, footer, page title / OG text, the free-mockup form and the CTA target, the security section.
- Hero repaint fix (10 Dec 2026): the entrance animation (`slam`) now ends with `filter:none` (it used to leave `blur(0)` on every headline word, a permanent filtered layer that repainted slowly on scroll back). When the intro ends, `hhStop` adds `hh-fin` to `<html>`, which hides the intro-only layers, the hero clip mask and the fixed star backdrop (same state returning visitors already get via `hh-skip`). The "See our work" button no longer uses a blurred backdrop. The word box is left-aligned and its width leads the roll; the roll travels ±70% so both words overlap mid-change.

## 10 Dec 2026 - B4 buttons + slide-up form
- New build step form_btn.py (after biz_slim, before build). Chain: hero_live work_alt intro_logo blackhole biz_slim form_btn build legal.
- Button system classes are wz-* (wb-* already used by work cards). Invert style, Action hover wording EN/BN.
- Old free-mockup form replaced by short #mockup section + slide-up sheet (fm-*). Every href="#mockup" opens it (hhClick hook + services CTA).
- Main CSS is unwrapped in the built page, so desktop-only rules must carry their own @media (min-width:768px).
- 10 Dec (later): fixed hero button bg (orbit glow showed through on hover), .wk-go hover text colour (global a:hover made it lime on lime), added CSS scroll-driven reveal for every section (sr-up/sr-h in form_btn.py, uses animation-timeline:view(), no JS).
- 10 Dec: legal pages (terms/privacy/copyright) get staged entrance + scroll reveal via LEGAL_FX in legal.py. nasta/osthir demos left with their own animations.
- 10 Dec: word-by-word stagger + blur-in on every section heading (sr-hw/sr-w, per-word view() ranges via --i; srVals in form_btn.py) and legal page headings (lg-w).
- 10 Dec: JS fallback (IntersectionObserver + WAAPI) for browsers without animation-timeline (iOS Safari <26, Firefox) in form_btn.py srFb and legal.py.
- 10 Dec: reveal is now time-based (IntersectionObserver + WAAPI) in every browser; the CSS scroll-driven version was removed (it was scroll-linked so looked like nothing when scrolling fast).
- 10 Dec: reveal replays every time an element re-enters the viewport (reset when fully out).
- 10 Dec: Security section is now the terminal scan (take A), Shadow DOM island #sfHost (safe_scan.py, step after form_btn; chain: ... biz_slim form_btn safe_scan build legal). Old attack demo/feature grid removed from the template (safeDots etc. vals now unused). JetBrains Mono added to the Google Fonts link.

## 10 Dec 2026 - Services rewrite ("What we do")
- The three-level cards are gone. #services is now four animated tabs (Websites, Software, Social media, Events) with a live looping preview each, EN/BN, phone + desktop. Built by `_source/build/services_tabs.py` (chain: ... safe_scan services_tabs build legal). Shadow DOM island `#svHost` (`svSync`/`svMount`), tabs auto-advance every 16s, pause when off screen, replay on re-entry, arrow keys work.
- The "Ask about this" button opens the slide-up form with the matching service chip already ticked.
- Heading: "One studio. Whatever you need to grow." Desktop now really breaks onto two lines (the old `<br>` never rendered; replaced with `.sr-br` and a width check in `srVals`).
- `@property --n` is injected into document.head (not supported inside Shadow DOM) for the counting numbers; BN digits use `counter(n, bengali)`.

## 10 Dec 2026 - Wording pass (no more "website only")
- `_source/build/wording.py` (chain: ... services_tabs wording build legal): process steps, FAQ (new first question "Do you only build websites?"), FAQ intro, process total line.
- legal.py: "Who we are", timeline and privacy form text now cover software, social media and events; last-updated date 10 Dec 2026.
- build.py: tab title "Webbo — Digital Studio, Dhaka", new meta description and share text; og.png regenerated (make_og.py, N5 Switch logo).
- Open for the owner to confirm: the free preview promise for software / social / events, and "FREE, NO COMMITMENT".
- FAQ: added software, social media and event questions (wording.py).

## Footer: "The switch" (10 Dec 2026)
- footer_switch.py (runs after wording.py, before build.py): replaces the old footer with a Shadow DOM island #ftHost. A switch powers on the WhatsApp / "Tell us what you need" (opens the form sheet) buttons; link columns, EN/BN toggle, back-to-top; resets when scrolled away and back.
- Instagram: set IG_URL (and IG_HANDLE) at the top of footer_switch.py, rebuild; the button and the Follow link appear. Empty = hidden. Facebook, LinkedIn, X are "soon" slots: add them the same way.
- 10 Dec 2026: Instagram set to https://www.instagram.com/webbo.inc/ (IG_URL in footer_switch.py).
- 10 Dec 2026: removed the 'Tell us what you need' card section (#mockup; the form sheet still opens from hero, services and footer buttons). Footer refined: brand column with social icons, centred 1120px layout, wiggle + hint if buttons are tapped while the switch is off, ripple press effect.
- 10 Dec 2026: footer: removed the 'READY WHEN YOU ARE' eyebrow and the 'Switched on. Say hi.' line.
- 10 Dec 2026: footer: removed the Instagram button from the switch buttons; Instagram stays as the icon in the footer brand column.
- 10 Dec 2026: removed 'FREE, NO COMMITMENT' wording; form note now reads 'Opens WhatsApp. No spam.'
- 10 Dec 2026: free mockup is for websites only; software, social media and events are confirmed after a consultation or meeting. Updated Process step 2 ('Mockup or meeting') and Terms ('Mockups and consultations').
- 10 Dec 2026: Bangla review pass: desktop nav 'FAQ' now shows 'প্রশ্নোত্তর' in Bangla (nFaq). No other untranslated visible text found (only brand names and demo data).

## Marketing assets (10 Dec 2026)
- `_source/marketing-assets/posters/`: the 3 Webbo posters (story 9:16 and square 1:1), rendered stills (png) and 8 s videos (mp4), plus their HTML sources (`p1-story.html` etc.) and `shoot.py` (Playwright script that renders stills and videos; it expects Chrome at /usr/bin/google-chrome and the HTML files in /home/claude/posters, so change those paths on a new machine). Starting material for the Instagram page @webbo.inc.
