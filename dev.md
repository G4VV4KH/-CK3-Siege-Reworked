# Siege Reworked development notes

## 0.1.3 for CK3 1.21.2

Updated for CK3 1.21.2. Rally points now follow the new army automation settings on the siege map. Siege and surrender mechanics are unchanged.

## 0.1.2 for CK3 1.21.1

Release 0.1.2 inherits seven native scenarios for the 0.1.1-dev.1 surrender and siege-report changes on CK3 1.21.1.1. Static localization checks cover 187 keys in nine languages. See [the verification summary](docs/verification.json) for the scope.

## 0.1.1 for CK3 1.21.1

Updated the siege map layer for CK3 1.21.1. Siege markers now coexist with the updated market and trader pins, route highlights and zoom behavior. The release was checked by static comparison with the installed game.

## Repository layout

The game reads the files under `mod/siege_reworked/`. Its portable launcher wrapper sits next to that directory. `publishing/description.en.md` is the English publication source for this revision. `README.md` includes the player guide and screenshots.

## Checking a change

To check localization locally, point the checker at the runtime and the `game` directory in your CK3 installation.

```sh
python tests/check_public_localization.py mod/siege_reworked "/path/to/Crusader Kings III/game"
```

The checker inventories the installed languages, checks the mod's explicit and implicit text keys, and compares substitutions and formatting across translations.

Public release 0.1.0 inherits gameplay evidence from 0.1.0-dev.8 on CK3 1.21.0.3. The acceptance record covers 29 native scenarios. Of those, 22 used the final source inventory and seven cover battle, AI and map paths checked for equivalence. The release adds seven translations and publication assets. A portable summary of the scope and remaining limits is in `docs/verification.json`.

When reporting a change to assaults, include the attacking army, the defenders remaining and the breach level. For negotiations, also record the siege controller, the offered title and who held the county after occupation and peace. A save from immediately before the order is particularly helpful.
