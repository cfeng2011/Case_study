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

Shorts, 14:00 (new ones take their day with `upload`, which costs nothing; an older one that loses or changes its day costs 50 units). Bold = new 3D puzzle, the strongest first; "up" = on YouTube with this date:
2 s88 (up, `replace`) · 3 **s183** (up, `replace`) · 4 s103 (up, `replace`) · 5 **s184** (up, `replace`) · 6 **s191** (up, `replace`) · 7 s178 (up, `replace`) · 8 **s198** · 9 s182 (up, `replace`) · 10 **s194** · 11 **s197** · 12 **s195** · 13 **s189** · 14 **s202** (three quick puzzles: 3/3?) · 15 s177 (up, `replace`) · 16 **s201** · 17 **s192** · 18 **s200** · 19 **s196** · 20 **s199** · 21 **s188** · 22 **s193** · 23 **s180** · 24 **s190** · 25 **s186** · 26 s109 · 27 **s179** · 28 **s187** · 29 **s185** · 30 s107 · 31 s104
February: 1 s125 · 2 s105 · 3 s126 · 4 s106 · 5 s77 · 6 s127 · 7 s87 · 8 s129 · 9 s98 · 10 s94 · 11 s123 · 12 s101 · 13 s89 · 14 s102 · 15 s96 · 16 s114 · 17 s110 · 18 s112. Rule: no two puzzles with rings or cutting on neighbouring days. s126, s77, s87 and s89 lie on YouTube without a date: `schedule` them (50 each) only a few days before, the plan may change. **The order is also in `en/b3/nextup.py` (CHAIN): every Short ends with a card that shows the next puzzle. Change both together, and put a changed Short together again (`render.py video`).**

## 2 January, after 08:00, before anything else (about 2,600 units, asked for by the owner; on 1 January the quota was used up)
- **First of all, before 14:00: today's Short:** `publish.py replace s88 2027-01-02T14:00:00Z` (the upload costs nothing, deleting the unpublished old version 50). Then the same for the others that were put together again on 2 January (new first second, or the card with the next puzzle at the end), one after the other, only if `check.sh` was ok: `replace s183 2027-01-03T14:00:00Z` · `replace s103 2027-01-04T14:00:00Z` · `replace s184 2027-01-05T14:00:00Z` · `replace s191 2027-01-06T14:00:00Z` · `replace s178 2027-01-07T14:00:00Z` · `replace s182 2027-01-09T14:00:00Z` · `replace s177 2027-01-15T14:00:00Z` · `replace s109 2027-01-26T14:00:00Z` · `replace s107 2027-01-30T14:00:00Z` · `replace s104 2027-01-31T14:00:00Z` · `replace s125 2027-02-01T14:00:00Z`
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
