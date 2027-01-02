# "195 Countries": manual of the second channel

English channel for everything about countries, maps and flags. Name on YouTube: "195 Countries" (the owner created it on 2 January 2027 as "Countries", because names with "gravity" were refused, and renamed it the same day; the profile picture is set, too), handle @countriesgravity, ID UC45hjrv8SU7-3AtPB7edckg. Authorized on 2 January, 14:31 UTC; first Short (s171) the same day at 18:00 UTC. All commands: `CH=cvg python3 publish.py …`; files, token, calendar and numbers are separate from Gut vs Math (`cvg/`, `~/.config/countriesvsgravity-youtube/`).

## The owner's decisions (1 January 2027, 23:15 to 23:40 UTC)
- The finished country videos must not go to waste, but not on Gut vs Math (wrong topic) and not on the owner's music channel Windmill. They get a channel of their own, under the same Google account.
- Same account, because the rules count the person, not the login: whoever has a terminated channel may not use **any** other channel (https://support.google.com/youtube/answer/2802168), and after a demonetization no related channel may apply for the Partner Program in that time (https://support.google.com/youtube/answer/1311392). So this channel has to stay clean: a strike here would hit all the owner's channels.
- No phone verification: one number is good for two channels a year, and both of the owner's numbers are used up. What is missing without it: custom thumbnails, films over 15 minutes, live streams (https://support.google.com/youtube/answer/171664). It is needed later for the Partner Program. This channel applies last, after the owner's others.

## Rules
- **No new production for now.** 54 finished videos are enough for more than two months. Gut vs Math comes first.
- **One Short a day (12:00 UTC, evening in South-East Asia), two long films a week (Wednesday and Saturday, 16:00 UTC).** Never two Shorts of the same kind in a row. 21 Shorts and 6 films are planned (`make.py`, `plan.json`), 27 wait in reserve. After 72 hours per video, and for the whole on 15 January: go on with the kinds that work, drop the others.
- **Not a template factory.** The Partner Program refuses mass-produced and repetitive videos. Our part that nobody else has: real outlines, real physics, a true number that came out of a run, and long films that are all different. If a kind does not run, it ends; it is not repeated with other countries.
- x19 and s176 are not taken over (they talk about Gut vs Math).

## Data and licenses (read at the source on 1 January 2027)
| What | License | What it asks for |
|---|---|---|
| Natural Earth (maps) | public domain, also commercial (https://www.naturalearthdata.com/about/terms-of-use/) | nothing; named anyway |
| world-countries (outlines, areas; in every map: Morocco and Western Sahara) | ODbL 1.0, section 4.3 | this sentence next to the video: "Contains information from world-countries, which is made available here under the Open Database License (ODbL)" |
| UN World Population Prospects 2024, by way of Our World in Data | CC BY 3.0 IGO / CC BY 4.0 | name and license |
| World Bank Open Data | CC BY 4.0 | name and license |
| US Census Bureau (states) | public domain | nothing; named anyway |
| flag-icons / drawings from Wikimedia Commons | MIT / public domain | named anyway |
| Fonts (Poppins), voice (Kokoro-82M) | OFL / Apache 2.0 | nothing in the video |

- No tiles, screenshots or pictures from Google Maps or any other commercial map. Music, sounds, physics and drawings: own code.
- `make.py` writes the block DATA AND LICENSES into every description, with the rule for the list of 195 and the sentence that the borders are no statement on any dispute. Parts that the map lists on their own (Somaliland, Northern Cyprus, Crimea) belong to their UN member; India never as an outline to be filled.
- AI: the description says that the narration is an AI voice. The switch for realistic altered content stays off: these are cartoons and simulations.
- Proof of our own work for an appeal: all scripts, seeds and run files are in this repository (`en/x04` … `en/x21`, `en/b3`).
