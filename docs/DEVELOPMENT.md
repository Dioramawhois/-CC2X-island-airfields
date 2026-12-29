# Developing Island Airfields

The supported player package is a separate Lua/content addon for the reviewed
Windows CC2 1.5.18-r2 client. It runs on the shared CC2X runtime (API 8, Lua API 2).
See the [installation guide](../workshop/installation/README.md) to play rather
than build the mod.

## Where to make changes

| Area | Source |
| --- | --- |
| Early island controller/spawn rules, event registration, flight policy, queues and refits | [Bridge module](../content/bridge.json) and [Lua sources](../content/bridge/) |
| Map markers, input, hangar/aircraft UI and carrier traffic display | [Screen helpers](../content/cc2x/ui/) |
| Reviewed in-memory screen edits for stock and Revolution | [Extension descriptor](../content/cc2x/screen_extensions.json) and [profile authoring](REVOLUTION_COMPATIBILITY.md) |
| Player package | [Package entry point](../package_lua.py), [recipe](../package_recipe.py), [package metadata](../package.json) and [source mod declaration](../mod.xml) |
| Python, Lua and SDK-host regressions | [Tests](../native/tests/) |

The older native director and Wasm experiments are [historical references](NATIVE_HISTORY.md),
not player package inputs. The stock and Revolution patch templates are still
used to author or verify screen profiles; do not ship the complete patched screens.

## Package locally

Use Python 3, a local development SDK checkout containing `tools/package_lua_mod.py`,
the reviewed client executable and a Lua 5.3 syntax checker. Pass the SDK path
explicitly when using a Git worktree. Give the packager a new output directory
whose parent exists; it does not install into the game or Workshop.

```powershell
python .\package_lua.py --sdk SDK --game GAME --luac LUAC --output NEW-ABSOLUTE-DIRECTORY
```

[The recipe](../package_recipe.py) checks the client executable against the
[reviewed generation rule](../integrations/owned-island-generation.json), refuses
whole-screen caches, and records the runtime hash pinned in [cc2x-sdk.json](../cc2x-sdk.json).
The pin describes the earlier verified equipment runtime used for packaging
metadata. It is not the SDK version reported for the 2.2.2 live check.
The [2.2.2 live acceptance record](verification/LIVE-ACCEPTANCE-2.2.2.json) identifies
the separate SDK 0.11.0-dev binary used in the ordinary-host run. Aircraft
refitting requires the equipment API introduced in SDK 0.9.0-dev.

Keep the [source mod declaration](../mod.xml) and [package metadata](../package.json)
in sync. The SDK generates the packaged XML from the JSON; its raw bytes need
not match the checked-in XML. In particular, the 2.2.2 acceptance hash is for
`mod.xml` inside the tested candidate, not the checkout's copy. Verify it against
the original candidate archive; check source metadata by comparing XML fields.

## Validate only the affected layer

```powershell
python -B -m unittest discover -s native\tests -p 'test_*.py'
python .\native\tests\run_lua_test.py --sdk SDK --zig ZIG
python .\native\tests\run_revolution_ui_test.py --sdk SDK --zig ZIG
python .\native\tests\run_addon_delivery_test.py --sdk SDK --zig ZIG --game GAME --revolution REVOLUTION_1_6_19 --revolution REVOLUTION_1_6_20
```

- Python tests cover package safety, metadata and profile generation without
  running the game.
- The flight runner uses a verified external SDK build and its matching Zig
  compiler (see [the runner](../native/tests/run_lua_test.py)); it exercises
  owned Lua against a synthetic engine, not live physics or networking.
- The UI runner exercises owned helpers with real Lua. The delivery runner uses
  legitimate local stock and Revolution screens for transformation and syntax
  checks; it does not execute third-party screen Lua.
- For live checks, follow the [UI acceptance checklist](AIRFIELD_UI_2_2.md#fresh-game-acceptance-before-publication)
  and [save/reload scenarios](LANDING_SAVE_RELOAD.md). Record the exact mod and
  SDK artifacts separately from offline results. Ordinary-host testing does not
  certify remote clients or dedicated servers.
