# Island Airfields 2.2.2

Give your captured islands an airfield: land aircraft, change their loadouts and send them back into action. Compatible with stock Carrier Command 2 and the original Revolution 1.6-19/1.6-20.

[Русская инструкция по установке и игре](README.ru.md) · [Русские заметки версии](workshop/release-notes-2.2.2.ru.md)

## Land, rearm, launch

- **Land:** on the vehicle-control map, drag an aircraft onto an airfield icon. This replaces its route.
- **Land after a route:** drag the route's final point onto the icon. Earlier movement and attack orders stay in place; landing starts when the aircraft reaches that point.
- **Rearm:** click the airfield, choose a parked aircraft from its four bays, then select a hardpoint and compatible equipment on the aircraft diagram. Refits are free; new attachments start with full ammunition.
- **Launch:** click **Launch** and choose a destination on the map.

A fully parked aircraft is removed from the active vehicle map and appears as a small silhouette beside its occupied bay. Landing aircraft stay visible, and launched aircraft return to the active list. Landing orders and queue status return after saving and loading.

## Install

Subscribe to [Island Airfields](https://steamcommunity.com/sharedfiles/filedetails/?id=3826940003) and the [CC2X SDK](https://steamcommunity.com/sharedfiles/filedetails/?id=3833014670). Keep your existing compatible SDK for this update. If installing CC2X for the first time, close the game and copy the SDK's `content/dinput8.dll` next to `carrier_command.exe`, then enable Island Airfields in **Mods** and restart.

With Revolution, enable **both** the original [Revolution](https://steamcommunity.com/sharedfiles/filedetails/?id=3460002110) and Island Airfields. Do not combine or replace their files.

Changing loadouts requires the SDK equipment API, introduced in CC2X 0.9.0-dev. SDK 0.8.1 cannot refit aircraft. See the [illustrated English installation guide](workshop/installation/README.md).

## Good to know

Exact airfield markers on islands that have never appeared in the game may require moving closer. Remote multiplayer clients and dedicated servers have not been verified; remote refits are disabled.

[2.2.2 release notes](workshop/release-notes-2.2.2.md)

## For mod developers

This addon uses Lua and the public CC2X API. See the [development guide](docs/DEVELOPMENT.md).