[![Bounty](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204) [![Rank](https://make.fun/badge/news-image-20261204/rebahan149/news-image-20261204-frontpage/rank.svg)](https://make.fun/bounty/news-image-20261204) [![Reward](https://make.fun/badge/news-image-20261204/rebahan149/news-image-20261204-frontpage/reward.svg)](https://make.fun/bounty/news-image-20261204)

# THE FRIDAY RECKONING — news-image-20261204

Entry for the make.fun bounty [news-image-20261204](https://make.fun/bounty/news-image-20261204):
"Sum up 4 December's world news in one image."

A broadsheet front page carrying **29 verified stories from Friday
4 December 2026**: Kyiv's day of mourning after three days of strikes
(33 killed, 217 injured), Edmundo González Urrutia's return to Venezuela
after two years of exile, ESA Gaia's most detailed Milky Way map yet,
Serbia's ruling-party election boycott, the EU's 30,000-place asylum
solidarity pool, Berlin's IRIS-T pledge, the Kremlin's denounced "leaked
call", a €112bn EU extreme-weather bill, the Sarov nuclear-centre fire
and Tiger Woods' return — plus 16 briefs, a pinned world map and a
"Friday in Numbers" strip.

The layout models the classic one-page world summary; every story was
checked against named outlets and briefings dated 4 Dec 2026 (UN HRMMU,
Reuters, AP, AFP, ESA, Save the Children and others) before it was
drawn. The full list with sources is in [stories.md](stories.md), and
items that turned out to belong to 3 December are named in the page's
footer strip instead of being passed off as Friday news.

## How it runs

`main.py` copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR`
(fallback `/output`). `build_page.py` is the original PIL generator that
produced `entry.png` from the verified story data; re-running it
reproduces the image byte for byte.
