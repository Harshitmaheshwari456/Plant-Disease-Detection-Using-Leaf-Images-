#!/usr/bin/env bash
# Download PlantVillage from Hugging Face and retain only Apple and Tomato images.
# The source archive is about 2 GB; the temporary archive is removed at the end.

set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "$0")" && pwd)"
ARCHIVE="$(mktemp "${TMPDIR:-/tmp}/plantvillage.XXXXXX.zip")"
STAGING_DIRECTORY="$(mktemp -d "${TMPDIR:-/tmp}/plantvillage.XXXXXX")"
cleanup() {
  rm -f "$ARCHIVE"
  rm -rf "$STAGING_DIRECTORY"
}
trap cleanup EXIT

printf 'Downloading PlantVillage from Hugging Face. This is approximately 2 GB.\n'
curl --fail --location --retry 3 --output "$ARCHIVE" \
  "https://huggingface.co/datasets/mohanty/PlantVillage/resolve/main/data.zip"

printf 'Extracting only Apple and Tomato images.\n'
unzip -q "$ARCHIVE" \
  "raw/color/Apple___*/*" \
  "raw/color/Tomato___*/*" \
  -d "$STAGING_DIRECTORY"

# The split files are separate Hugging Face files, not members of data.zip.
mkdir -p "$STAGING_DIRECTORY/splits" "$STAGING_DIRECTORY/Apple" "$STAGING_DIRECTORY/Tomato"
curl --fail --location --retry 3 --output "$STAGING_DIRECTORY/splits/color_train.txt" \
  "https://huggingface.co/datasets/mohanty/PlantVillage/resolve/main/splits/color_train.txt"
curl --fail --location --retry 3 --output "$STAGING_DIRECTORY/splits/color_test.txt" \
  "https://huggingface.co/datasets/mohanty/PlantVillage/resolve/main/splits/color_test.txt"

find "$STAGING_DIRECTORY/raw/color" -maxdepth 1 -type d -name 'Apple___*' -exec mv {} "$STAGING_DIRECTORY/Apple/" \;
find "$STAGING_DIRECTORY/raw/color" -maxdepth 1 -type d -name 'Tomato___*' -exec mv {} "$STAGING_DIRECTORY/Tomato/" \;
rm -rf "$STAGING_DIRECTORY/raw"

IMAGE_COUNT="$(find "$STAGING_DIRECTORY/Apple" "$STAGING_DIRECTORY/Tomato" -type f | wc -l | tr -d ' ')"
if [[ "$IMAGE_COUNT" -eq 0 ]]; then
  echo "No Apple or Tomato images were extracted. Existing Test files were left unchanged." >&2
  exit 1
fi

# Replace the old manually downloaded test images only after a valid dataset exists.
rm -rf "$PROJECT_ROOT/Test"
mv "$STAGING_DIRECTORY" "$PROJECT_ROOT/Test"
STAGING_DIRECTORY=""
printf 'Saved %s images under Test/Apple and Test/Tomato.\n' "$IMAGE_COUNT"
