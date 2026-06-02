# Quick Start Guide

## 5-Minute Startup

### For Windows Users (Easiest)

1. **Download** the latest `geo-photo.exe` from Releases
2. **Double-click** to launch
3. Done! The GUI will appear.

### For Python Users

```bash
# Navigate to project folder
cd geo_photo_app

# Install (one-time)
pip install -e .

# Launch GUI
geo-photo-gui
```

---

## Using the GUI

### Step 1: Select Folders

| Field | What to do |
|-------|-----------|
| **Source Folder** | Click "Browse..." → Select folder containing photos/videos |
| **Destination Folder** | Click "Browse..." → Select where organized files will go |

### Step 2: Configure Options

- **Dry Run** (checked by default): Preview changes without moving files. **Uncheck to actually organize.**
- **Copy Files** (checked): Copies files (original stays). Uncheck to move (original deleted).

### Step 3: Scan

1. Click **"Scan Folder"**
2. Wait for progress bar to complete
3. A popup shows how many files were found
4. Review the table to see:
   - **Filename**: Name of the file
   - **Type**: image or video
   - **Latitude / Longitude**: GPS coordinates
   - **Country / City**: Reverse-geocoded location
   - **Size**: File size in MB

### Step 4: Organize

1. Review the preview (optional)
2. Click **"Organize Files"**
3. Progress bar updates in real-time
4. Done! Files are organized in the destination folder

---

## Example Output Folder Structure

After running the organizer, your destination folder will look like:

```
organized_photos/
├── United States/
│   ├── New York/
│   │   └── 2024-05-18/
│   │       ├── IMG_001.jpg
│   │       └── IMG_002.jpg
│   └── Los Angeles/
│       └── 2024-05-18/
│           └── vacation.jpg
├── France/
│   └── Paris/
│       └── 2024-05-20/
│           └── eiffel_tower.jpg
└── Unknown/
    └── No Geotag/
        └── photo_without_gps.jpg
```

---

## Using the Command-Line Interface (CLI)

### See what will be organized (dry run)

```bash
geo-photo scan --source /path/to/photos
```

**Output:**
```
Filename                                 Country              City
---------                                -------              ---
photo1.jpg                              United States        New York
photo2.jpg                              France               Paris
```

### Actually organize files

```bash
geo-photo organize \
  --source /path/to/photos \
  --dest /path/to/organized \
  --copy \
  --dry-run
```

**Options:**
- `--source` (-s): Input folder
- `--dest` (-d): Output folder
- `--copy`: Copy files (default). Remove to move instead.
- `--dry-run`: Preview without moving (remove to actually organize)

**Success output:**
```
Scanning media files...
Extracting geolocation data...
Organizing files...
Progress: ████████████████ 100%

==================================================
Total files: 42
Success: 40
Failed: 0
Skipped: 2
```

---

## Troubleshooting

### "No geotag found"
- Your photos don't have GPS data embedded
- Check if your camera/phone was set to "record location"
- **Solution:** Files without geotags are moved to `Unknown/No Geotag/`

### Scan is very slow
- Nominatim (reverse geocoding) has rate limits (~1 request per second)
- For 100 files = ~2 minutes (normal)
- **Pro tip:** Results are cached, so re-scanning is faster

### "Permission denied" error
- You don't have write access to the destination folder
- **Solution:** Choose a folder where you have write permissions (Documents, Desktop, etc.)

### Photos aren't moving
- **Check:** Is "Dry Run" still enabled? Uncheck it first.
- **Check:** Do you have write permissions to destination folder?
- **Check:** See the "Logs" tab for error details

### GUI won't start
- Make sure PyQt5 is installed: `pip install PyQt5`
- Try the CLI instead: `geo-photo scan --source /path`

---

## Tips & Tricks

### 1. Always use Dry-Run First
- Check "Dry Run" option
- Organize files to preview what will happen
- See logs for any issues
- Uncheck "Dry Run" when ready

### 2. Use Different Destination Folders
- Don't organize into source folder (could mix things up)
- Use external drive for backup
- Easy to undo if something goes wrong

### 3. Large Libraries
- For 10,000+ files, expect:
  - Scan: ~15 minutes
  - Organize: ~5 minutes
  - Total: ~20 minutes (due to API rate limits)

### 4. Re-organize later
- Destination folder structure is: `Country/City/Date`
- Can re-run on same destination (uses conflict resolution)
- Old files remain; new files added

---

## What Gets Organized

### Supported Images
✅ JPG, JPEG, PNG, TIFF, GIF, BMP, WebP

### Supported Videos
✅ MP4, MOV, MKV, AVI, FLV, WMV, WebM, M4V, 3GP

### Data Extracted
- **GPS Coordinates** from EXIF (if available)
- **Location Name** (country, city) via reverse geocoding
- **Date Taken** (used for date-based subfolder)

---

## Getting Help

1. **Check Logs Tab**: Shows detailed error messages
2. **Read README.md**: Comprehensive documentation
3. **See INSTALL.md**: Installation troubleshooting
4. **GitHub Issues**: Report bugs or ask questions

---

## Next Steps

- ✅ **Scan** a small folder first (5-10 photos) to test
- ✅ **Review** the preview table before organizing
- ✅ **Use dry-run** to see what will happen
- ✅ **Organize** when confident
- ✅ **Verify** destination folder looks correct

Enjoy organized photos! 📸📍
