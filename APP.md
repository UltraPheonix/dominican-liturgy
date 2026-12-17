# Wrapping dominicanrite.com for the App Store and Google Play

The site is already an installable web app (PWA): `manifest.webmanifest`, the icons (with maskable ones for Android),
the iPhone and iPad home-screen tags and splash screens (`splash/`), and a service worker (`sw.js`) that keeps it working
offline. Chrome's installability check passes. Nothing below has been added yet; this is what a store version would need.

## Google Play: a Trusted Web Activity (the simplest)

A Trusted Web Activity (TWA) is a small Android app that opens the site full screen in Chrome. The site stays the app:
every push to `main` reaches the Play version at once, with no new release.

1. Generate the Android project with **Bubblewrap** (`npm i -g @bubblewrap/cli`, then `bubblewrap init --manifest
   https://dominicanrite.com/manifest.webmanifest`) or with **PWABuilder** (pwabuilder.com, "Package for stores").
2. Choose a package name (for example `com.dominicanrite.app`) and keep the signing key safe: Play needs the same key for
   every update.
3. Prove the app owns the site: add `.well-known/assetlinks.json` to the site, with the app's package name and the
   SHA-256 fingerprint of its signing key (Bubblewrap prints it). Without it, the app shows a browser bar at the top.
4. A Google Play developer account (a one-off fee), a privacy policy page (the site keeps choices only on the device;
   say so), the store listing (the manifest's screenshots and description are a start), and the content rating form.
5. Play asks for a target Android version that rises each year: rebuild with Bubblewrap when it does.

## App Store: a native shell around the site

Apple does not accept a plain web view of a website ("minimum functionality", guideline 4.2). It needs to feel like an
app: offline use, the phone layout as its own app, and the keep-awake while praying all help; native extras help more.

1. **Capacitor** (capacitorjs.com) is the usual way: an Xcode project whose web view loads the site's own files. Two
   ways to feed it:
   - bundle a copy of the site in the app (works offline from the first launch; each update needs a new App Store
     release), or
   - load `https://dominicanrite.com` in the web view with the service worker (updates as the site does; Apple reviews
     this more strictly).
2. Native pieces worth adding, each with a Capacitor plugin: keep the screen awake (Apple's web view does not offer the
   browser's Wake Lock everywhere), local notifications for the Hours, sharing a booklet's PDF, and printing through
   the iOS print sheet (check that single sheets and folded booklets still lay out as they do in Safari).
3. An Apple Developer account (a yearly fee), a Mac with Xcode to build and sign, the icons at Apple's sizes (from
   `icon.svg`; Apple's icon has no transparency and no rounded corners of its own), App Store screenshots for the
   iPhone and iPad sizes, a privacy "nutrition label" (no data collected, if that stays true), and review time.
4. The same Capacitor project can also build the Android app, if one tool for both stores is preferred to the TWA.

## Before either

- Decide who the publisher is (a person or the Order) and which account holds the keys.
- `sw.js`: add the maskable icons and `splash/` to what it keeps offline (suggested in the pull request), so the
  installed app has them without the network.
- Keep the site's own address the start of everything: both stores can then follow the site without a second copy.
