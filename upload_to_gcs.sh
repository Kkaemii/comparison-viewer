#!/bin/bash
# GCS Upload Script for Comparison Files
# Usage: ./upload_to_gcs.sh [bucket-name]

BUCKET_NAME="${1:-your-gcs-bucket-name}"
SOURCE_DIR="$(dirname "$0")"

echo "========================================="
echo "Uploading Comparison Files to GCS"
echo "========================================="
echo "Source: $SOURCE_DIR"
echo "Bucket: gs://$BUCKET_NAME/comparisons/"
echo ""

# Check if gsutil is installed
if ! command -v gsutil &> /dev/null; then
    echo "❌ Error: gsutil not found. Please install Google Cloud SDK."
    echo "Visit: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Upload with progress and make public
echo "Uploading files..."
gsutil -m rsync -r -d "$SOURCE_DIR/" "gs://$BUCKET_NAME/comparisons/"

# Make files publicly readable (optional)
echo ""
read -p "Make files publicly accessible? (y/N): " make_public

if [[ $make_public == "y" || $make_public == "Y" ]]; then
    echo "Setting public read permissions..."
    gsutil -m acl ch -r -u AllUsers:R "gs://$BUCKET_NAME/comparisons/"
    echo "✅ Files are now publicly accessible"
    echo "URL: https://storage.googleapis.com/$BUCKET_NAME/comparisons/index.html"
else
    echo "Files uploaded but not made public"
fi

echo ""
echo "✅ Upload complete!"
