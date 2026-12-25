#!/usr/bin/env bash
# Builds Aurora Icon Pack into an APK. Needs: JDK 17, Android SDK build-tools 34 and platform 34.
# Set ANDROID_HOME to your SDK. Usage: ./build.sh
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
SDK="${ANDROID_HOME:-$HOME/android-tools/sdk}"
BT="$SDK/build-tools/34.0.0"
AJ="$SDK/platforms/android-34/android.jar"
OUT="$ROOT/build/apk"
VERSION_NAME="1.0.0"
APK="$ROOT/Aurora-Icon-Pack-$VERSION_NAME.apk"

rm -rf "$OUT" && mkdir -p "$OUT/res/drawable" "$OUT/res/values" "$OUT/res/xml" "$OUT/classes" "$OUT/dex"

# Resources: PNG icons and launcher icons are typed from the files themselves.
cp "$ROOT"/app/src/main/res/drawable-nodpi/*.png "$OUT/res/drawable/"
cp "$ROOT"/app/src/main/res/drawable/*.xml "$OUT/res/drawable/"
cp "$ROOT"/app/src/main/res/mipmap-xxxhdpi/*.png "$OUT/res/drawable/"
cp "$ROOT"/app/src/main/res/values/*.xml "$OUT/res/values/"
cp "$ROOT"/app/src/main/res/xml/icon_pack.xml "$OUT/res/xml/"
cp "$ROOT"/app/icon_map.json "$ROOT"/app/src/main/assets/icon_map.json 2>/dev/null || true

"$BT/aapt2" compile --dir "$OUT/res" -o "$OUT/compiled.zip"
"$BT/aapt2" link -o "$OUT/unsigned.apk" -I "$AJ" \
  --manifest "$ROOT/app/src/main/AndroidManifest.xml" --java "$OUT/gen" \
  -A "$ROOT/app/src/main/assets" "$OUT/compiled.zip"

javac -source 8 -target 8 -bootclasspath "$AJ" -d "$OUT/classes" \
  $(find "$ROOT/app/src/main/java" "$OUT/gen" -name "*.java")
"$BT/d8" --lib "$AJ" --min-api 26 --output "$OUT/dex" $(find "$OUT/classes" -name "*.class")

# Add the dex to the APK.
unzip -p "$OUT/unsigned.apk" > /dev/null
cp "$OUT/unsigned.apk" "$OUT/withdex.apk"
(cd "$OUT/dex" && zip -q "$OUT/withdex.apk" classes.dex)
"$BT/zipalign" -f 4 "$OUT/withdex.apk" "$OUT/aligned.apk"

KS="$ROOT/aurora.keystore"
if [ ! -f "$KS" ]; then
  keytool -genkeypair -keystore "$KS" -alias aurora -keypass aurora123 -storepass aurora123 \
    -keyalg RSA -keysize 2048 -validity 10000 \
    -dname "CN=Aurora Icon Pack, OU=Aurora, O=Aurora, C=DE"
fi
"$BT/apksigner" sign --ks "$KS" --ks-pass pass:aurora123 --key-pass pass:aurora123 \
  --min-sdk-version 26 --v1-signing-enabled true --v2-signing-enabled true --v3-signing-enabled true \
  --out "$APK" "$OUT/aligned.apk"
"$BT/apksigner" verify "$APK" && echo "Signed OK: $APK"
