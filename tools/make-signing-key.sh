#!/bin/sh
# Makes the release signing key for the Quest app, once. The user runs this; nothing is printed or committed.
#
#   sh tools/make-signing-key.sh
#
# Writes ~/.ms-signing/quest/keystore.jks and keystore.properties (read by app/build.gradle.kts), mode 600.
# BACK THESE UP: if the key is lost, the app can never be updated. Never put them in a repository.
set -eu
dir="$HOME/.ms-signing/quest"
if [ -e "$dir/keystore.jks" ]; then echo "A key already exists in $dir; not touching it."; exit 1; fi
mkdir -p "$dir"; chmod 700 "$dir"
pass="$(openssl rand -base64 24 | tr -d '/+=\n')"
keytool -genkeypair -v -keystore "$dir/keystore.jks" -storetype JKS -alias muslimsalat-quest \
  -keyalg RSA -keysize 4096 -validity 10000 -storepass "$pass" -keypass "$pass" \
  -dname "CN=MuslimSalat, O=MuslimSalat" >/dev/null 2>&1
umask 077
cat > "$dir/keystore.properties" <<PROPS
storeFile=$dir/keystore.jks
storePassword=$pass
keyAlias=muslimsalat-quest
keyPassword=$pass
PROPS
chmod 600 "$dir/keystore.jks" "$dir/keystore.properties"
echo "Done. Key and properties are in $dir (not shown). Back that folder up."
