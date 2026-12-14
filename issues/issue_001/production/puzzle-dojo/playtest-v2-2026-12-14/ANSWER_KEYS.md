# Original-v1 answer keys (facilitator only)

**Do not hand to testers.** Generated from `data/*.json` by `build_pack.py`. Not a publication approval.

## 1 Crossword

Grid (`#` = blank):

```
TUB#T##E##J##
##E#A#MARKET#
#BEAR##R##T#T
#E###SON####E
#LIGHT####SPA
#L###O##N#K##
##EVERYBODY#T
APE##M##B###U
##LAND#COUPON
H##L#R##D#E#N
I##I#A#MYRTLE
D##COIN##A##L
EDGE#N#LAMP##
```

| # | Dir | Answer | Clue | Source kind |
|---|---|---|---|---|
| 1 | A | TUB | Bath basin | general |
| 6 | A | MARKET | Place to shop | general |
| 7 | A | BEAR | Great Lost ___ (restaurant and bar) | lore |
| 9 | A | SON | Male child | general |
| 10 | A | LIGHT | Brightness | general |
| 11 | A | SPA | Relaxing resort | general |
| 13 | A | EVERYBODY | "Contributors ___," says the standing credit | lore |
| 15 | A | APE | Gorilla or chimp | general |
| 16 | A | LAND | Motto: "We're all looking for a place to ___" | lore |
| 18 | A | COUPON | Rotating pizza savings clipped from the paper | lore |
| 21 | A | MYRTLE | Hissy neighborhood cat whose ink mark authenticates the paper | lore |
| 23 | A | COIN | Change in your pocket | general |
| 24 | A | EDGE | Border | general |
| 25 | A | LAMP | Green ___ community room, listed in the City Beat calendar | lore |
| 2 | D | BEE | Honey maker | general |
| 3 | D | TAR | Road paving material | general |
| 4 | D | EARN | Make money | general |
| 5 | D | JET | Fast plane | general |
| 7 | D | BELL | Fog signal that rings | local |
| 8 | D | TEA | Hot brew | general |
| 9 | D | STORMDRAIN | Underground passage for street runoff | lore |
| 11 | D | SKY | Blue overhead | general |
| 12 | D | NOBODY | "Published by ___," says the standing credit | lore |
| 13 | D | EEL | Slippery swimmer | general |
| 14 | D | TUNNEL | Dug route through a hill or under a street | lore |
| 17 | D | ALICE | Bored black fly who eavesdrops on the neighborhood | lore |
| 19 | D | PET | Household animal | general |
| 20 | D | HIDE | Conceal | general |
| 22 | D | RAM | Male sheep | general |

## 2 Sudoku

Seed 57, 31 givens, rated **Medium**, human-solvable without guessing: True; technique steps: `{"naked_single": 45, "hidden_single": 5, "locked_candidates": 3, "naked_subset": 0, "hidden_subset": 0, "x_wing": 0}`.

```
764932581
195748263
238561974
613879425
572314698
849625137
486257319
357196842
921483756
```

## 3 Neighborhood Search

Message: **FOUNDYOURWAY** (first unused letter in each row, top to bottom). Message cells (row, col): [[1, 2], [2, 8], [3, 2], [4, 2], [5, 2], [6, 4], [7, 4], [8, 4], [9, 4], [10, 4], [11, 4], [12, 1]].

| Word | Start (row, col) | Direction |
|---|---|---|
| UNDERGROUND | 1, 1 | S |
| CASSIOPEIA | 12, 9 | N |
| LIGHTHOUSE | 11, 12 | N |
| PORTLAND | 5, 3 | S |
| QUALITY | 1, 6 | E |
| SEAGULL | 6, 2 | S |
| HARBOR | 2, 2 | E |
| COFFEE | 6, 6 | S |
| MYRTLE | 10, 15 | NW |
| TUNNEL | 9, 7 | N |
| FERRY | 11, 8 | N |
| CRUST | 1, 15 | S |
| DONUT | 11, 10 | N |
| PIZZA | 3, 3 | E |
| ALICE | 11, 5 | N |
| FOG | 5, 14 | S |

```
UFDEPQUALITYTAC
NHARBOROEECEKBR
DUPIZZALAATSDWU
ENRLATLRILUUNES
RDPRFNEEEEEORFT
GSOYACNAPULHEON
REROEONYOTETOGR
OATUCFURIUWHRIE
UGLRIFTRSNEGAYH
NUAWLELESOLIHGM
DLNAAETFADFLITN
YLDKADTRCKFTNLM
```

## 4 Pizza Cipher

Plain text: MEET ME BELOW / THE GREEN LAMP

Ciphertext: PHHW PH EHORZ / WKH JUHHQ ODPS; shift 3.

Source for destination: content/classifieds/inventory.json: 'Meet beneath the green lamp at seven'.
