# Aurora Icon Pack

A free, open-source icon pack for Android. No paywall, no account, no ads, no internet permission.

![App icon](app/icon.png)

## Download

- **GitHub Releases:** [Aurora-Icon-Pack-1.0.0.apk](https://github.com/zzu6404-crypto/aurora-icon-pack/releases/download/v1.0.0/Aurora-Icon-Pack-1.0.0.apk)
- **Download page:** [aurora-icon-pack-x0jftn.freebuff.site](https://aurora-icon-pack-x0jftn.freebuff.site)
- **Source archive:** [aurora-source.zip](https://aurora-icon-pack-x0jftn.freebuff.site/aurora-source.zip)

SHA-256 of the APK: `e5ad4c1d075b65458353ee181829bccc4e2ee5946695192527f19a28e60e9077`

The APK is signed with a self-made key. Android may show a "from unknown source" warning, because the app is not from Google Play.

## What is inside

- 96 dark glass icons with a colour glow, drawn as vector tiles (own style, no copied logos)
- Icon browser with search inside the app
- Switch the app's own icon between Default, Dark, Light, Violet and Sunset
- Short guide on which launcher reads icon packs

## How to apply

- **Nova, Smart Launcher, Niagara, Lawnchair:** launcher settings -> Icon Pack -> Aurora Icon Pack
- **Samsung, Nothing, OnePlus, OPPO, Realme:** phone theme settings -> Aurora
- **Pixel, Xiaomi, Vivo, Honor:** install a launcher like Nova or Smart Launcher first

## Build it yourself

```bash
./build.sh
```

Needs JDK 17 and Android SDK build-tools 34 plus platform 34 (`ANDROID_HOME` set).

Icons are generated with `tools/make_icons.py` and `tools/make_launcher_icons.py` (Python 3 + Pillow).

## Release workflow

`.github/workflows/publish-release.yml` downloads the built APK from the download page, checks its SHA-256, attaches it to release `v1.0.0` and commits the source files to `main`.

## License

MIT. Icons and code are original work. App names and brands belong to their owners; the tiles only hint at what an app is.
