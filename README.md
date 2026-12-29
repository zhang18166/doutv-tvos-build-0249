# Unsigned tvOS build

Builds a modified 0.2.57 (59) based on [DouTV 0.2.49](https://github.com/qitiandashengsunwukong/DouTV/tree/2556698cde59520e34b67b95580cf38ff4ead938) for tvOS arm64. The workflow uses the committed Xcode project and verifies the source archive SHA-256. No signing credentials are required.

[Corresponding source](https://codeload.github.com/qitiandashengsunwukong/DouTV/zip/2556698cde59520e34b67b95580cf38ff4ead938) · [GPL-3.0](https://www.gnu.org/licenses/gpl-3.0.html)

Local account slots, QR login shortcut and directional playback changes are in tv.patch (GPL-3.0). Icon.swift prepares the custom icon before Xcode asset compilation. This is an unofficial build.

This version includes docked comments, a remote guide, timed autoplay and standard and wide Top Shelf artwork. The illustrated assets are custom. No user photos or account data are included.

Press Left to dock comments while switching videos. Press Left again to read, or Left on a comment to return to playback. Hold the center button for a temporary speed change. The standard and wide Top Shelf renditions are built for both simulator and device. No extra bundle or entitlement is needed.
The Top Shelf extension uses a full-screen carousel with a single, locally bundled illustration. Icon.swift prepares 1920×1080 and 3840×2160 renditions from OceanSky.png and keeps the separate static fallback. Preserve CorgiShelf.appex when signing. Both actions open the main feed. The extension reads no account or network data.
