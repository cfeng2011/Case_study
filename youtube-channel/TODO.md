# Things with a date (UTC) — done ones are deleted
Gut vs Math unless it says CH=cvg (second channel, `cvg/CHANNEL.md`). Quota: own limit about 1,000 units a day, reset 08:00 UTC.

## The owner's rule of 1 January 2027
Only the original line (gut against maths and physics). **One Short a day at 14:00, one long film every four days at 17:00.** No countries, maps or flags.

## The plan for January (written on 2 January; what is on YouTube is shown by `publish.py calendar`)
Why: the linked bagel (s76, a cut in 3D) is the only Short that grew on after its first thousand views, and "cut and fit" is also what the research found strongest. So the long 3D ladders come first, and the strongest Shorts take the earliest days.

| long film, 17:00 | |
|---|---|
| 3 Jan | x03 (is set) |
| 7 Jan | **x01** 12 cutting puzzles (instead of q03) |
| 11 Jan | **x23** 12 physics puzzles (instead of ep04) |
| 15 Jan | **x02** the doubling ant (instead of q04) |
| 19 Jan | **x24** 12 puzzles that look impossible (words, scenes, picture, texts done; else q04) |
| 23 Jan | **x25** 14 physics puzzles that look like magic (words, scenes, picture, texts done; else q03 or ep06) |
| 27 Jan | ep04 or ep05 |

Shorts, 14:00 (new ones take their day with `upload`, which costs nothing; an older one that loses or changes its day costs 50 units). **Changed on 2 January, 03:55: one "cut it" puzzle every other day**, because the linked bagel (s76) is the only Short that keeps growing (3,527 views after 14 hours, all others stop at 900 to 1,450), and ten cutting puzzles with food were lying at the end of the queue. In between the physics puzzles. Bold = not on YouTube yet; "up" = on YouTube, still to be replaced by the version with the big words and the next-puzzle card:
2 s88 ring cut (up) · 3 s183 Mona Lisa on 2 nails (up) · 4 **s93** donut, 3 cuts · 5 s184 holes in a straw (up) · 6 s191 100 cats (up) · 7 s178 2 rings cut (up) · 8 **s198** scale · 9 **s79** cheese cube · 10 **s194** mouse holds a car · 11 s182 3 rings (up) · 12 **s197** falling bottle · 13 **s91** orange and Earth ring · 14 **s201** wheel on a rope · 15 **s84** square cake for 7 · 16 **s195** 2 balloons · 17 **s72** cake, 3 cuts · 18 s103 slinky (up) · 19 **s92** cake with a hole · 20 **s202** 3 quick puzzles · 21 **s90** pizza off center · 22 **s200** boat on a bucket · 23 **s95** brownie · 24 **s189** spinning handle · 25 **s99** 17 blocks · 26 **s192** bike pedal · 27 **s71** triangle table · 28 s177 sprinkler (up) · 29 **s97** SAT question · 30 **s187** 2 balls · 31 **s180** unlink 2 rings
February: 1 s188 · 2 s75 · 3 s196 · 4 s186 · 5 s199 · 6 s86 · 7 s193 · 8 s179 · 9 s109 · 10 s185 · 11 s190 · 12 s104 · 13 s107 · 14 s125 · 15 s105 · 16 s126 · 17 s106, then s83 s73 s74 s80 s82 s78 s77 s127 s87 s129 s98 s94 s123 s101 s89 s102 s96 s114 s110 s112. s126, s77, s87 and s89 lie on YouTube without a date: `schedule` them (50 each) only a few days before. **The order is also in `en/b3/nextup.py` (CHAIN): every Short ends with a card that shows the next puzzle. Change both together, and put a changed Short together again (`render.py video`).** After 7 January the plan may change again: look at the numbers first.

## 2 January, after 08:00, before anything else (about 2,600 units, asked for by the owner; on 1 January the quota was used up)
- **First of all, before 14:00: today's Short:** `publish.py replace s88 2027-01-02T14:00:00Z` (the upload costs nothing, deleting the unpublished old version 50). Then the same for the others that were put together again on 2 January (big words at the start, card with the next puzzle at the end), one after the other, only if `check.sh` was ok: `replace s183 2027-01-03T14:00:00Z` · `replace s184 2027-01-05T14:00:00Z` · `replace s191 2027-01-06T14:00:00Z` · `replace s178 2027-01-07T14:00:00Z` · `replace s182 2027-01-11T14:00:00Z` · `replace s103 2027-01-18T14:00:00Z` · `replace s177 2027-01-28T14:00:00Z` · `replace s109 2027-02-09T14:00:00Z` · `replace s104 2027-02-12T14:00:00Z` · `replace s107 2027-02-13T14:00:00Z` · `replace s125 2027-02-14T14:00:00Z`. s93 takes 4 January, s79 9 January (new uploads, free).
- The rest of the old dates (9 to 26 January) away: `publish.py hold ep03 s20 s04 s31 s156 s24 s44 x17 s35 s18 s09 s33 s151 s28 x14 s15 s36 s22 s34 s155 s32 s131 ep07 x08 s133 s134 s135 s136 x13 s53 s59 x07 s41 s43 s42 s48 s40 s13 s10 s38 s65 s26 s68 s62 s52`
- The others get their day by `upload NAME TIME` when they are rendered (free)
- q03, ep04, q04, ep06 lose their dates when the film that takes their place is on YouTube with a date (not earlier, so that no film day stays empty)
- Then `publish.py calendar`: one Short every day, a long film on 3, 7, 11, 15, 19, 23, 27 January, nothing else
- `publish.py assets q07 list` (50), and the closing sentence on own music and sounds for the public long films: `publish.py sync` q01 q02 q05 q06 q07 ep01 ep02 (350)

## Before they go public
- **s87 before 6 February: `sync`** (the description on YouTube shows \n instead of a new line; repaired here on 1 January; s103 and s104 get the right one with `replace`)
- The older flat ones in the reserve (s65 s68 s62 s52) have new titles here; `publish.py sync NAME` (50 each) before they are ever used
- First comments (`comment.txt`) are ready for all long films up to 27 January
- x01 rendered, checked and uploaded before 7 January, x23 before 11 January, x02 before 15 January (17:00); each needs `assets NAME thumb,list,captions` (about 500 units)

## First comment + playlist, twelve minutes after the film goes public (reminders are set; they move with the films)
x03 3 Jan · x01 7 Jan · x23 11 Jan · x02 15 Jan · 19, 23 and 27 Jan

## 7 January
- compare the formats of the original line (3D puzzles, 3D experiments, physics races, simulations, infinity, numbers): share of engaged views, share watched, subscribers per 1,000 views
- **did the big words in the first second help?** Shorts from 2 January on have them (`en/b3/hooks.py`), the ones before do not (49 to 58 % engaged views among those with more than 300 views). Compare at the same age, at least five Shorts. And the card with the next puzzle: views of the next Short that come from the channel page or from "other"?
- ask the owner (Studio on the phone): x01 as "related video" of the linked bagel s76 and the other cutting Shorts; links in Shorts descriptions and comments cannot be tapped

## Second channel, Countries vs Gravity (`CH=cvg`; the name may become Countries and Gravity: `cvg/name.txt`)
- Waiting for the owner: channel created, authorization link opened. Then `CH=cvg python3 publish.py exchange 'URL'`, `check`, name into `cvg/name.txt`, ID into `publish.py`, `cvg/make.py`, `cvg/make.py plan DAY`, banner in the right name, upload the first week with its dates, and after 08:00 UTC `channel go` and the banner (100 units)
- 15 January: which kinds work? Plan the 27 in reserve, or stop
