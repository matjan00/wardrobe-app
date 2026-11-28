# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

One person: the owner (Mateusz), using it on his Android phone as an installed web app. Interested in menswear with a vintage, workwear and ivy leaning (Timecatcher, G.H.Bass Weejuns, selvedge denim). Not a designer or developer. Uses it mostly while getting dressed in the morning (quick: pick or log today's outfit) and in relaxed moments in the evening (organising the closet, planning outfits, thinking about what to buy).

## Product Purpose

A personal closet manager, in the spirit of Indyx. In order of importance:

1. Plan outfits: put looks together from pieces he owns and plan which day to wear them.
2. Know the closet: every piece in one place with its photo, size, measurements, price and details.
3. Ideas and wishlist: decide what to buy next (fewer, better pieces), informed by what he owns and what he likes.



## Positioning

A private, free, single-user closet that lives on his own phone: no account, no ads, no social feed, works offline. Pieces arrive with clean cut-out shop photos and real size-chart measurements, because Claude imports them from shop links, order emails or descriptions and publishes them as app updates.

## Operating Context

- Installed from https://matjan00.github.io/wardrobe-app/ to the Android home screen; opened one-handed.
- Morning use is quick and task-focused; evening use is browsing and planning.
- New pieces mostly come in through Claude (links, order emails, descriptions → import tool → "Update available" in the app). He can also add and edit everything on the phone, including his own photos.
- Prices are in złoty.

## Capabilities and Constraints

- Rebuilt 2026-11-28 (owner asked for less info per piece and recommendations). Tabs: Closet, Outfits (my outfits + Lookbook from data/looks.json matched to the closet), Ideas (style quiz profile, basics check, ideas from data/ideas.json ranked by taste then new outfits, like / not for me / have similar, wishlist), Learn (lessons and brand guide from data/learn.json). Real Vinted finds per idea in data/finds.json (Claude refreshes via the vinted tool on the laptop); wishlist price = target, finds at or under it show as deals.
- A piece is: photo, name, brand, type (shirt, tee, knit, trousers, shoes, outer, acc), colour, style (casual, smart casual, office), optional price and link. No sizes, measurements, season, wear history, calendar or stats (owner removed them).
- Outfit picture: a simple photo grid of the pieces (owner's choice). No avatar, mannequin or AI try-on (tried and rejected).
- Ideas come from Claude in docs/data/ideas.json. Two-way sync: every device with the GitHub key saved in Settings merges docs state in the private repo matjan00/wardrobe-data (feedback.json, newest change wins, deletions included; own photos stay on their device). Claude reads it before new suggestions.
- Budget per piece: about 500 zł knitwear, 600 zł trousers and shoes. Secondhand (Vinted) welcome. No slim-fit trousers.
- Single static HTML file in `docs/`, vanilla JS, no build step, hosted on GitHub Pages. Data in localStorage, own photos in IndexedDB, offline via service worker. Every release goes through `node tools/release.cjs "note"` so the phone shows an update notice.
- Everything must stay free to run.
- No sync between devices; backups are exported files.

## Brand Commitments

- Name: Wardrobe.
- Language: English.
- Voice: plain, friendly, short. The owner is not technical, so no jargon.

## Evidence on Hand

Real pieces in `docs/data/items.json` with photos in `docs/img/` (Timecatcher trousers, jacket, jeans and five T-shirts; G.H.Bass and Zara loafers). No testimonials or usage data; none should be invented.

## Product Principles

1. Getting dressed comes first: the most common morning actions take one or two taps.
2. His real clothes, shown honestly: real photos and real measurements over illustrations or guesses.
3. Private and his own: no accounts, nothing leaves the phone except backups he exports.
4. Every piece is fully editable on the phone.
5. Calm and uncluttered: an organising tool, not a shop.
