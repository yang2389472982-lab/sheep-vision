SheepCapture Windows x64 EXE
============================

This is a portable build. Python does not need to be installed separately.

START (Windows WeChat on the same PC)
1. Extract the downloaded ZIP to a normal writable folder.
2. Double-click SheepCapture.exe.
3. In Windows Settings > Network & Internet > Proxy, enable manual proxy:
   Address: 127.0.0.1
   Port: 6666
4. While the proxy is enabled, visit http://mitm.it in your own browser and follow the Windows certificate installation instructions only if you understand and accept the security implications. Trusting a proxy CA allows it to inspect HTTPS traffic while trusted; remove that trust after use.
5. Launch the game in WeChat and enter the relevant mode.
6. The generated online_data.json is saved beside SheepCapture.exe.
7. Press Ctrl+C to stop. Turn the Windows proxy setting off afterwards.

PHONE MODE
Run from Command Prompt: SheepCapture.exe --phone
Phone capture is only for your own devices on a trusted local Wi-Fi network. Do not use public Wi-Fi. Configure the phone's Wi-Fi proxy to the PC IPv4 address and port 6666. Only install/trust the proxy CA if you understand the implications. Remove the proxy setting and certificate trust after use.

SECURITY
- The capture addon only handles matching game-start response bodies for the configured game host.
- It does not print or save request headers, Cookie, or the game token.
- It does not bypass certificate pinning. If the game refuses the proxy certificate, stop; do not attempt to evade that protection.
- Do not share online_data.json or proxy logs publicly.

LIMITS
- This program only captures map data. It does not play the game, submit scores, or guarantee compatibility with the current game service.
- Game API and map formats may have changed since the original 2023 SheepSolver 1.1.0 release.
- Network capture works only where the app/device honors the configured proxy and trusts the proxy certificate.

LICENSE
SheepSolver-derived project components are distributed under AGPL-3.0. See the upstream LICENSE included in the release package. This portable executable is supplied as-is.
