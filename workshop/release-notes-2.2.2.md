# Island Airfields 2.2.2 client beta 1

This update fixes where landing routes end: the landing marker now attaches to the airfield icon, not the island centre. Drop a landing onto the icon's full outline, including the nose.

- **Land now:** drag the aircraft onto the airfield. This replaces its route.
- **Land after other orders:** drag the last route point onto the airfield. Earlier movement and attack orders remain.
- **Manage parked aircraft:** open the airfield to see its four hangar bays, change loadouts and launch aircraft.

Future landing orders show as ROUTE until the aircraft reaches them and return after a save/load. Parked aircraft no longer appear in the active vehicle list. The bay grid shows occupied spaces; landing aircraft remain visible.

No new SDK DLL is needed if you already have a compatible installation. Refitting requires the CC2X equipment API introduced in 0.9.0-dev; SDK 0.8.1 cannot change aircraft loadouts. See the [installation guide](installation/README.md).

Compatible with stock CC2 and original Revolution 1.6-19/1.6-20. Exact airfield markers on islands that have never appeared in the game may require moving closer. Remote clients and dedicated servers are unverified.

[Русские заметки версии](release-notes-2.2.2.ru.md) · [Workshop](https://steamcommunity.com/sharedfiles/filedetails/?id=3826940003) · [Download and source](https://github.com/Dioramawhois/-CC2X-island-airfields/releases/tag/v2.2.2-client-beta.1)
