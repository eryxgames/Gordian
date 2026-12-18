# Gordian Moon

A strategy game by turns on a moon where machines fail, set in the
[Eryxian universe](https://github.com/eryxgames/eryxian/wiki). Made with
[CLIo](https://github.com/eryxgames/CLIo): it plays in a terminal, and in a browser.

```
║    ┏━╮┏━┓┏━┓╺┳┓╻┏━┓┏┓╻    ║
║    ┃╺┓┃ ┃┣┳┛ ┃┃┃┣━┫┃┗┫    ║
║    ┗━┛┗━┛╹┗╸╺┻┛╹╹ ╹╹ ╹    ║
║           MOON            ║
║         a game by         ║
║       Daniel Sandner      ║
```

You speak for a hold on Gordian Moon. Iron works there; anything cleverer than iron does not,
for long. Set the households to their works, build, learn, read the sky - and watch what the
hold draws to itself, because the more there is of it, the more notice it gets.

**Status: early (0.10.0).** One hold, Fer of the Fers, in two tellings:

- **The Last Generation** - twenty-four seasons, the six years before the Nearing. One wall to hold.
- **The Great Year** - eighty-eight seasons, from one Nearing to the next: three ages of knowing
  (the Tell, the Polis, the Republic), and four ways to meet the end - behind the wall (**the
  Hold**), bound to Rigs and Taros (**the League**), down in the ruin of Kalhir (**the
  Awakening**), or away in the starsail made whole (**the Departure**).

Fer begins with households and no heroes. Heroes step out of the households when something is
done well, and what was done says who comes: a wall brings a warden, a first cut a delver, a
finding a startalker. Fer keeps five at a time; they grow by what they do, and they can be lost.

There is a march to send them into. The Erebus is taken deck by deck - the hold, the crew deck,
the engine room, the bridge with its voice, the vault under everything. The Nine Doors open one
at a time, each harder, each with something behind it. Rigs has a ring to ride in and yards full
of rumour.

And there is what gathers. The lair on the Salt Stair grows every season it is left alone. What
comes down from it does not only test the wall: it takes the quarry, the diggings, the wreck, and
stays until it is driven out. Dread rises with it, sign by sign, and at the end of the signs
something walks out of the west that the songs do have a name for.

## Play

You need Python 3.8 or newer, and nothing else.

```
git clone https://github.com/eryxgames/Gordian
cd Gordian
python play.py            # or: ./play.sh (Linux, macOS), play.bat (Windows)
python play.py --mode year     # straight to the Great Year
python play.py --difficulty warrior   # and the path, unasked: listener, warrior
```

A new game asks two things: which telling (the last six years, or the whole Great Year) and
which path - the **Path of a Listener** (the moon as it is) or the **Path of a Warrior**
(harder: what comes to the wall comes stronger, the households eat more, dread gathers fast;
and the score counts for more). A third path opens when the Warrior's has been walked to a
hold that stood. `new` at the prompt (or New game in the menu) begins again, asking both.
Ctrl+C leaves the game at once, with the terminal as it was; `save` first if the season is
worth keeping.

The game is this folder; the engine is [CLIo](https://github.com/eryxgames/CLIo). The first time,
`play.py` fetches the engine named in `engine.json` into `.clio/` here - a folder git ignores, so
it never shows in this repository - and after that it only starts the game. `python play.py
--update` fetches the engine again; `python play.py --engine ../CLIo` uses a CLIo you already
have. Whatever follows goes to the engine: `python play.py --check` looks the game's files over.

With a CLIo of your own beside it, the long way round still works:

```
cd CLIo
python clio.py ../Gordian              # play
python clio.py ../Gordian --check      # look the game's files over
python -m engine.realm ../Gordian 12   # a steward plays each telling twelve times: how often Fer stands
python -m engine.realm ../Gordian fer 12 --difficulty all   # ...the short one, at every level
```

**Two views.** In the **screen** view the map of the march, the stores and the sky stay at the
top of the window, and the season's news and your orders scroll under them. In the **text** view
everything is told in words, with no map. `view` goes from one to the other (`view text`, `view
screen`). The screen wants a terminal about 30 rows by 115 columns to show all of it; in a small
window, or where the output is not a terminal, the map is written above the words instead.

**Orders.** `orders` (or `o`) opens everything you can do as a menu: end the season, build,
learn, set hands to the works, send each hero somewhere or have him do a working, look things
over, change the view, save. Move with the arrow keys and Enter; the menu lies over the map.
`hands` is the works as sliders (left and right move a household), with what the season will
bring as they stand; `hands feed`, `hands guard` and `hands even` set them all. `hero gram` is a
hero's own page: level, each strength and how near it is to growing, what he has done.
**Fights.** When something reaches the wall, or a hero meets it on the road, you can lead the
fight: three rounds, and each round it shows what it is about to do - come straight on, circle
for the gap, or stand and wait. Lock shields answers a rush, going in answers one that waits,
taking them from the scarp answers a feint; each can be used once, so the question is when. A
startalker has a fourth answer. Or leave it to the captains; `fights` turns the rounds off.

Everything can be typed as well:

At the prompt: `end` (or `e`) ends the season; `build` and `find` alone list what can be built
and learned; `put 2 quarry` sets hands to a work; `works`, `sky`, `news`; `save`, `load`,
`quit`; `steward 4` lets the steward play four seasons. `map` lists the places of the march and
what can be done at each; `heroes` lists the heroes; `send ilka erebus salvage` sends one to a
place to do a thing, `send sen quarry` to stand there, `recall sen` home. `name ilka Kara` gives
a hero a name of yours; one of them has none until it is earned. `workings` lists what the heroes
can do at home (`talk sen ward`, `make dru spear`); `gear` lists what is in store, and `give spear
ilka` hands it out.
Some workings must be learned: found (on the Erebus, behind the Nine Doors), come to with a
hero's second title, or taught by one hero to another (`teach vey drill gram`). `follow gram 2`
sends two households from the works to walk with a hero as his spears; a strider gentled or
called in waits at the gate, and `give strider gram` gives it.

What a hero comes by (a find on the road, a door's gift, a mount brought in) is his to take up
first: you see what it gives beside what he has, and choose whether he takes it or it goes to
the store or the stable at Fer. In his orders, **Gear and ride** shows what he carries and
rides and what each thing waiting at Fer would give in its place.

A fight you lead is fought on a field: three lanes, your line along them, a reserve to send
each round, heroes as captains, and an enemy that masses, feints or stands (`fights stands` for
the older way, `fights auto` to leave fights to the captains). A captain can work something
on the lane he stands in, each working once a fight: a singer's **dirge** weakens what comes
down it for the rest of the fight; a startalker's **squall** thins it far more, for one round;
**reading the drift** shows the next round as it truly comes; a strong arm can **close the
line** where it was breached.

A hero sent to hunt, patrol, dowse, scout or smoke the hold keeps at it season after season,
and grows by it, until given another order (`rest ilka` has a hero leave off).

Out on a road or at a far place a hero may fall in with someone: a peddler of Iren, a master
of Riad, a Gor drover with a string of striders. One such meeting a season at most, and never
in a season when something attacks.

The great fights (the Nearing, the Tread, the Lair-moth, the Blinder, Meksurg, the
Interruptor) are announced on a screen of their own, with their own music. The game ends on a
reckoning: how it went in numbers, what your doings left behind in the world, and what is sung
of each hero.

Each hero has a number: press it in the orders, or type it alone at the prompt, to go straight
to that hero's orders (`send 2 grove hunt` works too).

Enter alone opens the orders; Left or Esc on their first page closes them. When the game ends,
each hero gets a line of song for what that hero did (`songs` says them as they stand).

## The world, in short

- **Er** is a real double star in Lyra, 49 light-years from here: HD 176051, a G-type star
  (**Er Prime**) and a K-type star (**Er Minor**) that circle each other every 61 years. It can
  be seen with the naked eye under a dark sky.
- **Gord**, a giant planet, circles Er Prime in 2.8 of our years. **Gordian Moon** circles Gord.
- A year on the moon has four seasons, by where Er Minor stands: **Ember** (it lights the night),
  **Setting**, **Deep** (true dark), **Rising**.
- Every 61 years the two suns come close: **the Nearing**. The drift of the sky rises to it, and
  everything on the moon moves.
- The moon is very old and may have been built. Devices fail there. Some of what walks it was
  made, long ago, and does not fail.

`docs/names.md` lists the names in use and where each comes from. `docs/lore-notes.md` holds
the notes of the first version (2024-25), not yet brought into line with the above.

## What is where

```
play.py  play.sh  play.bat  engine.json            start the game; which CLIo it runs on
game.json  scenes.json  items.json  texts.json     the game, as CLIo reads it
realms.json                                        the hold: seasons, drift, stocks, works, findings,
                                                   events, threats, sites, heroes - every name and
                                                   number is here. "great" is the Great Year: it is
                                                   "like" "fer", and holds only what differs
docs/                                              names, older lore notes, how a release is made
tools/build.py                                     builds the game with its engine inside, for a release
itch/                                              the itch.io page: its texts, cover and screenshots
.github/workflows/release.yml                      a tag builds, and pushes to GitHub and itch.io
legacy/prototype/                                  the first version in Python (2024-25), kept for reference
```

Everything a player reads is in `realms.json` and `texts.json`: peoples, places, heroes, works
and events can be renamed and rewritten there without touching code. A name is written once - a
hero's or a site's `name` in `realms.json`, or an entry of `words` in `game.json` (the people,
the ship, the Nearing, Gord) - and every text in every file says it by its id (`{name:fer}`,
`{name:vey}`, `{name:ship}`), so changing a name changes it everywhere. Where each place stands on
the screen is its `at`; the screen itself is `panels`; when a hero steps out of the households is
his `rise`.

Copyright Daniel Sandner. The engine is CLIo (Apache-2.0).
