# Siege Reworked

## At a glance

- 🟢 Version 0.1.2 · Targets CK3 1.21.1.
- 🟢 Standalone. Storm a fort, sally out with its garrison, or starve it into surrender.
- 🟢 Languages: English, French, German, Japanese, Korean, Polish, Russian, Simplified Chinese and Spanish.
- 🔴 An assault is a battle. Losing at the walls can send your army into retreat.

## Tired of vanilla sieges that drag on while your army waits?

You reach a castle with enough men to surround it. Do you storm the walls today, or give your siege engines another month to open a breach? If you command the garrison, a divided besieging force might be your best chance to break out.

## Getting started

1. **Read the walls.** Click the siege icon on the map. The bar shows how many defenders remain. The wall icon distinguishes intact walls, a small breach and a large breach. Siege reports are on by default and show the troop counts for the reported siege. You can turn them off in Decisions and still issue orders from the siege window.
2. **Keep up the blockade.** An active blockade costs the garrison men each day. Artillery adds to those losses. Siege towers and ladders do no bombardment damage. Food shortages hit on day 45, starvation on day 90, and disease can spread during a long siege. Hover over the food, health and artillery indicators for the figures. At **25 defenders or fewer**, keep the besiegers in place to receive the fort without a battle.
3. **Choose when to fight.** Use **Storm the fort** to fight the garrison. A small breach strips one tier of wall protection, a large breach strips two, and the defenders lose one more when the garrison bar reaches halfway. As defender, use **Make a sortie** to attack the besiegers in the open, giving up your wall advantage.
4. **Stay for the handover.** If you win the assault, keep your army at the fort and let time advance until occupation registers. If the defenders repel an assault, survivors return to the walls. Survivors of a sortie also return, even after a defeat in the field. Your retreating army can come back and try again.

## Command and terms of surrender

A ruler present in the fort takes command when eligible. Otherwise the garrison looks for a serving local knight with the highest Martial. Other eligible local knights can share the captain's fate in negotiations.

Campaign rules let you set how often the AI considers assaults and sorties. At the normal setting it reviews the situation every 21 days. An army with siege engines may wait for a breach or more garrison losses before committing.

**Negotiated surrender** adds **Offer surrender** beside **Make a sortie** in the siege window. If the besieged fort is in your personal domain, you can offer the keys even in your liege’s war. The local commander can also offer terms before an assault. The besieger can grant safe conduct or order the surrendered captain and knights executed at a cost of 250 Prestige. **County grants upon surrender** adds a third choice at a county capital. A besieger of duke rank or higher can offer the county to an eligible captain. A captain who accepts can receive it as the besieger's direct vassal while the war is still being fought. Both rules are off by default. Enable both for the county offer.

## Compatibility and load order

The base game is sufficient. The mod replaces `gui/window_siege.gui` and `gui/map_icon_layer.gui`, changes siege settings in `NSiege`, and adjusts `siege_base_capture_chance` to honour safe conduct. Mods that alter the same files or values may need a compatibility patch. Load a patch after both of its parents.

## Saves and known limits

A new campaign gives access to all three game rules. Keep a separate save before adding the mod to an existing war or removing it during a siege. A defeated assault force follows CK3's normal retreat. The same army can recover its breaches, siege days, hunger and disease by returning to the same fort in the same war within 180 days.

## Feedback and support

For siege reports, include the holding, your side, the game rules and, if possible, a save from just before the order.

- [Report an issue on GitHub](https://github.com/G4VV4KH/-CK3-Siege-Reworked/issues)
- Email: g4vv4kh@gmail.com

### [Want to support my work? Donate on Ko-fi 💛](https://ko-fi.com/g4vv4kh)

## Find this mod elsewhere

- [Steam Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3847315392)
- [Paradox Mods](https://mods.paradoxplaza.com/mods/170008/Any)
- [Nexus Mods](https://www.nexusmods.com/crusaderkings3/mods/474)
- [GitHub](https://github.com/G4VV4KH/-CK3-Siege-Reworked)

## My other mods

### Standalone mods

- [Parley: The Negotiating Table](https://steamcommunity.com/sharedfiles/filedetails/?id=3811090081) — negotiate diplomatic agreements.
- [Marriage Calculation Assistant](https://steamcommunity.com/sharedfiles/filedetails/?id=3811100163) — compare and sort marriage candidates.
- [Your Own Hegemony](https://steamcommunity.com/sharedfiles/filedetails/?id=3811201582) — found a custom hegemony.
- [Vassalization Extended](https://steamcommunity.com/sharedfiles/filedetails/?id=3813943691) — choose Forced Vassalization terms without a county limit.
- [Court Automation](https://steamcommunity.com/sharedfiles/filedetails/?id=3814028714) — automate court positions and recruit courtiers or knights.
- [Nomad Autorefill](https://steamcommunity.com/sharedfiles/filedetails/?id=3814793283) — automatically reinforce nomadic Men-at-Arms using herd or gold.
- [Tax Collection Automation](https://steamcommunity.com/sharedfiles/filedetails/?id=3815381275) — automatically assign tax collectors and optimize tax jurisdictions.
- [Council Assignment Automation](https://steamcommunity.com/sharedfiles/filedetails/?id=3815689627) — automate council appointments and optimize councillor assignments.
- [Strategist Assistant](https://steamcommunity.com/sharedfiles/filedetails/?id=3827659479) — plan armies, recruitment and wars.
- [Title Domination](https://steamcommunity.com/sharedfiles/filedetails/?id=3828276945) — proclaim uncreated titles through diplomacy and war.
- [Accolade Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3836819350) — choose accolade attributes or knights first and set rank limits.
- [Traitor Trials](https://steamcommunity.com/sharedfiles/filedetails/?id=3843236809) — judge defeated rebels after a war.

### Compatibility patches

- [[compatch] CAA + CA](https://steamcommunity.com/sharedfiles/filedetails/?id=3816373375) — use Council Assignment Automation and Council Autopilot together.
- [[compatch] SA + NA](https://steamcommunity.com/sharedfiles/filedetails/?id=3846587662) — use Strategist Assistant and Nomad Autorefill in the same Military window.

## Credits

Cover artwork was generated with AI.

## Screenshots

Scenes from in-game sieges with the English interface.

![The siege window shows Jerusalem’s 1,440 defenders and 20 siege weapons. Choose Storm the fort to call an assault.](docs/gallery/01-jerusalem-siege.jpg)

The siege window shows Jerusalem’s 1,440 defenders and 20 siege weapons. Choose Storm the fort to call an assault.

![The assault becomes the Battle of Jerusalem. Here, 5,247 besiegers face 1,415 defenders.](docs/gallery/02-garrison-battle.jpg)

The assault becomes the Battle of Jerusalem. Here, 5,247 besiegers face 1,415 defenders.

![With both surrender rules enabled, Baron Balian offers the keys to Jerusalem. Grant safe conduct, offer him the county or order the garrison executed.](docs/gallery/03-terms-of-surrender.jpg)

With both surrender rules enabled, Baron Balian offers the keys to Jerusalem. Grant safe conduct, offer him the county or order the garrison executed.

## Contributing

See the [development notes](dev.md) for source layout, local checks and reporting a siege.
