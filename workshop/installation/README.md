# Install Island Airfields

[Русское руководство по установке](README-ru.md).

Compatible with Windows Carrier Command 2 **1.5.18-r2**. Works with stock CC2 or the original Revolution **1.6-19/1.6-20**. For Revolution, enable both mods.

## First install: CC2X

If compatible CC2X is already installed, you do not need to replace it for Island Airfields 2.2.2. Otherwise:

1. Subscribe to [Island Airfields](https://steamcommunity.com/sharedfiles/filedetails/?id=3826940003) and [CC2X SDK](https://steamcommunity.com/sharedfiles/filedetails/?id=3833014670) in Steam. Wait for the download to finish.
2. Close Carrier Command 2. Open the CC2X Workshop folder:

   `steamapps/workshop/content/1489630/3833014670/content`

   Copy `dinput8.dll` from this folder.
3. In Steam, open **Library → Carrier Command 2 → Manage → Browse local files**. Paste `dinput8.dll` beside `carrier_command.exe`.
4. Launch the game, enable **Island Airfields** in **Mods**, and restart. For Revolution, enable the original **Revolution** mod too.

![Installation overview](images/03-installation-flow.png)

![Find the SDK DLL](images/01-sdk-file.png)

![Copy the DLL into the game folder](images/02-game-folder.png)

Steam does not update a DLL copied manually to the game folder. Keep a backup of any known loader; do not overwrite an unidentified `dinput8.dll`.

## How to play

- **Land:** on the vehicle-control map, drag an aircraft onto the airfield icon. This replaces its route.
- **Land after other orders:** drag the route's final point onto the icon. Earlier movement and attack orders remain.
- **Rearm:** click the airfield, select a parked aircraft in one of four bays, choose a hardpoint and compatible equipment.
- **Launch:** click **Launch**, then choose the destination on the map.

Refitting is free; new attachments start with full ammunition. Equipment changes require the CC2X equipment API introduced in SDK **0.9.0-dev**; SDK 0.8.1 cannot refit.

## Need help?

Unknown screen versions are skipped rather than changed. An exact marker on an island the game has not revealed yet may require a closer approach. Remote multiplayer clients and dedicated servers are unverified.

When reporting a problem, include your game and SDK versions, enabled mods, steps to reproduce it, and `cc2x.log` from the game folder.
