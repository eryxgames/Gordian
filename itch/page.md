# Gordian Moon: the itch.io page

Everything for the page at itch.io, ready to paste. The pictures are in this folder: `cover.png`
(630 x 500) and `screenshots/` (five, in the order to upload them). They are drawn from the game's
own output, at 100 to 104 columns.

## Title

Gordian Moon

## Short description (the line under the title, and in search)

Hold the last lit place on a moon where machines die. A turn strategy of seasons, heroes and a burning sky, played in the terminal.

## Suggested settings

| Field | Value |
| --- | --- |
| Kind of project | Downloadable |
| Classification | Games |
| Genre | Strategy |
| Tags | turn-based, text-based, strategy, sci-fi, fantasy, management, singleplayer, retro, ascii, terminal |
| Platforms | Windows (the `windows` upload), Linux and macOS (the `win-linux-mac` upload) |
| Release status | In development |
| Input | Keyboard |
| Average session | About an hour (to be checked against a real game) |

## The page text

**Sixty years ago the two suns drew close, the sky burned for two years, and three holds went dark. It is about to happen again.**

You have six households in a break in the scarp, a wall made of old hull plate, and twenty-four seasons before the Nearing. On this moon anything cleverer than iron fails. A starship lies wrecked beyond the scarp with its beacon still calling. Under the oldest hull something is ringing, though nothing strikes it. And every lamp you keep burning is seen by what walks the flats.

Gordian Moon is a turn strategy for the terminal: one season a turn, a whole world in text, lines and colour.

### What makes it worth your evening

**Every light is a risk.** The relics from the wreck feed and warm your people, and they are *noticed*. The more old power you run, the more comes to the wall. You are always choosing between a hold that is comfortable and a hold that is quiet.

**Heroes are grown, not hired.** Fourteen of them can rise out of your own households, and what your people did well decides who comes: hold a defence and a warden steps forward, send riders far and one earns a name. They walk the map, learn workings and teach them, carry what they find, tame what they ride, lead spears, get hurt, and sometimes do not come back.

**Fights you can read.** A fight is three lanes and three rounds. The enemy shows what it means to do (come straight on, mass on one side, feint) and you answer with where your captains stand and where the reserve goes. A singer's dirge weakens a lane for the whole fight. A startalker's squall breaks one charge. Reading the drift shows the next round as it truly comes.

**Enemies with their own rules.** The Lair-moth makes for the brightest thing on the flats. The Interruptor silences every startalker near it and has to be pulled down by hand. Nobody has ever seen a Blinder; watch-fires just go out. Bugrats eat iron. The great ones are announced on a screen of their own, with their own music.

**A sky that plays against you.** The drift runs Still, Flowing, High or Storm, and higher as the Nearing comes. Under a storm iron sings, dead devices wake for an hour, startalk is at its strongest and your machines wear fastest.

**Places that open slowly.** Nine doors in the scarp, built in front of something older. The decks of the Erebus, with a crew still alive behind a sealed door and a voice on the bridge. Each takes a hero, seasons, and nerve.

**What you did is remembered.** The game ends on a reckoning: the numbers, then what your choices left behind in the world (the castaways' children on your wall, or a hold on the flats that owes you nothing), then the one line the next generation sings of each hero. Some are grand. Some are not.

**Two games in one.** *The Last Generation* is the six years before the Nearing: one hold, one wall. *The Great Year* is all eighty-eight seasons from one Nearing to the next: three ages, a generation that grows old, more land, and four different ways to meet the end.

**Two paths, and a third to earn.** Walk the Path of a Listener or the harder Path of a Warrior. Hold the wall as a warrior and another path opens.

### How it plays

- One season a turn. Set hands to the works, give your heroes their orders, end the season, read what happened.
- Everything is on the keyboard: Enter opens the orders, arrows and Enter choose, a number picks a hero, Esc goes back. Or type the orders (`send gram quarry`, `build wall`, `end`) if you prefer.
- The hold, the map and the sky stay at the top of the screen; the story scrolls under them. A plain-text view is one key away.
- `save` whenever you like. `new` begins again. `steward 3` lets a steward play three seasons for you while you watch.

### Install and play

**Windows, nothing to install.** Download `gordian-moon-windows`, unzip it anywhere, and start **Gordian Moon.bat**. Python is inside the folder. Use Windows Terminal if you have it: the lines and colours look best there.

**Linux, macOS, or Windows with Python.** Download `gordian-moon` (the smaller one), unzip, and in a terminal in that folder run:

```
python3 play.py
```

It needs Python 3.8 or newer and nothing else. The engine is in the folder; nothing is fetched and nothing is installed.

**Android.** In Termux: `pkg install python`, unzip the smaller download, `python play.py`.

**The terminal.** At least 80 columns wide; 100 by 30 or more shows the whole map. Any font with line-drawing characters.

### Where it stands

Version 0.20, in development. The short game and the long game are both playable to their ends. Updates are free and will keep coming: more to find, more that walks, and a second people, the beast-breeding Gors. Tell me what worked and what did not: it changes what comes next.

### Credits

Made by Daniel Sandner (eryxgames). Gordian Moon is set in the Eryxian universe. It runs on CLIo, my open-source engine for games in the terminal.

## Screenshots, in order, with what each shows

1. `1-the-march.png`: the season screen. The hold, the map with heroes abroad and threats on the road, the stores, the drift (a storm now, high next), and the story under it.
2. `2-the-fight.png`: a fight with the Lair-moth. Three lanes, captains placed, a squall and the dirge chosen for the round.
3. `3-the-lair-moth.png`: a great enemy announced, with what is at stake.
4. `4-orders.png`: the orders over the screen. Heroes by number, where each is and what each is at.
5. `5-the-reckoning.png`: the end. The numbers, and what the game left behind.

## To check before the page goes public

- Play the Windows download once on a clean machine: it is built by the release workflow and has not been tried on Windows.
- "About an hour" for a short game is a guess. Time one.
- The price, and whether the page says "free updates", are yours to set.
