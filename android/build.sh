#!/usr/bin/env bash
set -euo pipefail
# Run from project root with SDK tools, platform and bundletool paths set.
: "${TOOLS:?}" "${PLATFORM:?}" "${BUNDLETOOL:?}"
d=$(mktemp -d)
mkdir -p "$d"/{assets,classes,base/manifest,base/dex}
cp index.html "$d/assets/"
"$TOOLS/aapt2" compile --dir android/res -o "$d/res.zip"
"$TOOLS/aapt2" link --proto-format -o "$d/base.zip" -I "$PLATFORM/android.jar" --manifest android/AndroidManifest.xml -A "$d/assets" "$d/res.zip"
unzip -qo "$d/base.zip" -d "$d/base"
mv "$d/base/AndroidManifest.xml" "$d/base/manifest/"
java -m jdk.compiler/com.sun.tools.javac.Main -source 8 -target 8 -classpath "$PLATFORM/android.jar" -d "$d/classes" android/Main.java
"$TOOLS/d8" --lib "$PLATFORM/android.jar" --min-api 26 --output "$d/base/dex" "$d"/classes/com/sraveena/rentproof/*.class
(cd "$d/base"; zip -qr "$d/module.zip" .)
java -jar "$BUNDLETOOL" build-bundle --modules="$d/module.zip" --output="$d/release.aab"
java -jar "$BUNDLETOOL" validate --bundle="$d/release.aab"
cp "$d/release.aab" "${OUTPUT:-RentProof-unsigned.aab}"
