# Meshtastic node planner

A free, browser-only helper for people building a [Meshtastic](https://meshtastic.org) node.

Choose your LoRa region, what the node is for (pocket node, messenger without a phone, GPS tracker, home node, solar repeater, base station), how you want to build it (ready device, board plus parts, or DIY), and any must-haves. The page then:

- ranks the boards that fit and explains why, with the caveats worth knowing;
- says which frequency version to buy for your region;
- lists the other parts: antenna, battery or power supply, solar panel, GPS or screen add-ons, case, cable;
- estimates battery and solar panel size from the node's average current;
- gives a setup checklist: flashing, pairing, region, preset, role.

Everything runs locally in the browser. No data is sent anywhere.

## Sources

- Region frequency ranges, power limits and duty cycles: the firmware region table in `src/mesh/RadioInterface.cpp`.
- Radio chips and web flasher names: the board definitions under `variants/` in the firmware.
- Band versions, batteries, connectors and solar inputs: the makers' product pages and the Meshtastic device docs.

Hardware changes often. Check the exact frequency version on the shop page before you buy. If something here is wrong or out of date, please open an issue with a link to the source.

## Run locally

Open `index.html` in a browser, or serve the folder with any static server. `build.py` joins the files in `src/` into `app.js`.

## Related

- [Meshtastic boot log doctor](https://github.com/drutsan/meshtastic-boot-log-doctor): explains why a node's radio did not start, from its serial log.

## License

MIT, see [LICENSE](LICENSE).

Unofficial community tool, not affiliated with or endorsed by Meshtastic LLC or any hardware maker listed. Meshtastic® is a registered trademark of Meshtastic LLC.
