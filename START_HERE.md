# 🚀 START HERE

Welcome to **Geo-Photo Organizer** — a professional desktop application that automatically organizes your photos and videos by location!

---

## 📍 What This App Does

Your photos have hidden GPS data (if taken with a camera or smartphone). This app:

1. **Finds** all your photos and videos
2. **Reads** the GPS coordinates (latitude, longitude)
3. **Looks up** the country and city name for each location
4. **Organizes** them into folders like:
   ```
   Photos/
   ├── United States/New York/2024-05-18/photo1.jpg
   ├── France/Paris/2024-05-20/eiffel.jpg
   └── Japan/Tokyo/2024-06-01/temple.jpg
   ```

**Perfect for**: Travel photos, family memories, photo library backup & organization!

---

## ⚡ 5-Minute Quick Start

### Option A: Windows Users (Easiest — No Python Needed)

```bash
1. Download: geo-photo.exe from Releases
2. Double-click to run
3. Select your photo folder
4. Click "Organize"
5. Done! 📸
```

### Option B: Python Users (Command Line)

```bash
pip install -e .
geo-photo-gui
```

Then same as Option A (steps 3-5).

---

## 📖 Documentation

| Document | Read When |
|----------|-----------|
| **README.md** | Want overview & features |
| **docs/USAGE.md** | Want step-by-step guide |
| **docs/INSTALL.md** | Having installation issues |
| **docs/ARCHITECTURE.md** | Want to understand code structure |
| **PROJECT_SUMMARY.md** | Want complete overview |
| **QUICK_REFERENCE.sh** | Want command reference |
| **CONTRIBUTING.md** | Want to contribute code |

---

## 🎯 The Main Window (What You'll See)

```
┌─────────────────────────────────────────────────────────┐
│ Geo-Photo Organizer v0.1.0              [_][□][X]       │
├─────────────────────────────────────────────────────────┤
│                                                           │
│  Step 1: Select Folders                                 │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Source: [/path/to/photos         ] [Browse...]  │    │
│  │ Dest:   [/path/to/organized      ] [Browse...]  │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│  Step 2: Configure Options                              │
│  ┌─────────────────────────────────────────────────┐    │
│  │ ☑ Dry Run (preview only)                        │    │
│  │ ☑ Copy Files (uncheck to move)                  │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│  Preview & Organize  |  Logs                            │
│  ┌─────────────────────────────────────────────────┐    │
│  │ Scanned Media Files:                            │    │
│  │ ┌─────────────────────────────────────────────┐ │    │
│  │ │ File      │GPS      │Country   │City    │Sz │ │    │
│  │ ├───────────┼─────────┼──────────┼────────┼───┤ │    │
│  │ │photo1.jpg │40.7,    │USA       │NY     │2MB│ │    │
│  │ │           │-74.0    │          │       │   │ │    │
│  │ │photo2.jpg │48.8,    │France    │Paris  │3MB│ │    │
│  │ │           │2.3      │          │       │   │ │    │
│  │ └─────────────────────────────────────────────┘ │    │
│  │ Progress: ████████████░░░░░░░░░░░░  50%        │    │
│  └─────────────────────────────────────────────────┘    │
│                                                           │
│ [Scan Folder] [Organize Files]                          │
│                                                           │
└─────────────────────────────────────────────────────────┘
```

---

## 🔄 How It Works (Simple Version)

```
1. You: Select source folder (your photos)
            ↓
2. App: Scans and finds all JPG, PNG, MP4, MKV, etc.
            ↓
3. App: Reads GPS data from each file's EXIF metadata
            ↓
4. App: Converts GPS coords to country/city name
         (e.g., 40.7,-74.0 → United States, New York)
            ↓
5. Preview: Shows what will be organized
            ↓
6. You: Click "Organize"
            ↓
7. App: Copies/moves files to Country/City/Date folders
            ↓
8. Done: Your photos are beautifully organized! 🎉
```

---

## 📸 Supported Photo & Video Formats

### Photos ✅
JPG · PNG · TIFF · GIF · BMP · WebP

### Videos ✅
MP4 · MOV · MKV · AVI · FLV · WMV · WebM · M4V · 3GP

### Location Data Source
EXIF GPS metadata (embedded by camera/smartphone)

---

## ⚠️ Important: Dry-Run First!

**Always** check "Dry Run" on your first try:

```
Dry Run = ON  → Preview only (no files moved)
Dry Run = OFF → Actually organize files
```

This way you can see what will happen before it happens! ✅

---

## 🆘 Troubleshooting

### "No geotags found"
Your photos don't have GPS data. Check:
- Camera was in GPS mode
- Smartphone location services were on
- Files will go to `Unknown/No Geotag/`

### Scanning is slow
Reverse geocoding talks to OpenStreetMap API (~1 sec per location). Normal!

### "Permission denied"
Choose a folder you have write access to (Documents, Desktop, etc.)

### GUI won't start
```bash
pip install PyQt5
python -m geo_photo.main
```

---

## 💡 Tips

1. **Test First**: Try with 5-10 photos before running on thousands
2. **Use Dry-Run**: Always preview before organizing
3. **Backup**: Keep originals somewhere safe
4. **External Drive**: Organize to USB drive for portability

---

## 🛠️ For Developers

```bash
# Install with dev tools
pip install -e ".[dev]"

# Run tests
pytest tests/

# Format code
black src/ tests/

# Launch app
python -m geo_photo.main
```

See `CONTRIBUTING.md` for full dev guide.

---

## 🎓 What's Inside This Package

```
✅ Professional Python package (pyproject.toml)
✅ PyQt5 desktop GUI
✅ Command-line interface (CLI)
✅ Core business logic (scanner, EXIF, geocoder, organizer)
✅ Unit tests (pytest)
✅ Complete documentation (7 guides)
✅ Build scripts (Windows .exe, wheel, sdist)
✅ MIT License (open source)
```

---

## 🚀 Next Steps

### 1️⃣ Install
```bash
# Windows: Download geo-photo.exe
# Or: pip install -e .
```

### 2️⃣ Test with Sample Photos
Gather 5-10 photos with GPS (from camera or smartphone)

### 3️⃣ Run with Dry-Run
- Select source folder
- Select destination folder
- Check "Dry Run"
- Click "Scan" → "Organize"
- Review the Logs tab

### 4️⃣ Run for Real
- Uncheck "Dry Run"
- Click "Organize Files"
- Wait for completion
- Check destination folder

### 5️⃣ Enjoy Organized Photos! 📸

---

## 📚 Full Documentation

- **`README.md`** — Features & overview
- **`docs/USAGE.md`** — Step-by-step user guide
- **`docs/INSTALL.md`** — Installation help
- **`docs/ARCHITECTURE.md`** — Technical details
- **`PROJECT_SUMMARY.md`** — Complete project overview
- **`QUICK_REFERENCE.sh`** — Common commands
- **`CONTRIBUTING.md`** — For developers

---

## ❓ Have Questions?

1. Check the **Logs tab** in the GUI for detailed messages
2. Read **`docs/USAGE.md`** for step-by-step guide
3. See **`docs/INSTALL.md`** for installation troubleshooting
4. Review **`docs/ARCHITECTURE.md`** for technical questions

---

## 📝 License

MIT License — **Free and open source!** ✅

Use it, modify it, share it. See `LICENSE` file.

---

## 🎉 Ready?

```bash
# Download geo-photo.exe (Windows)
# OR
pip install -e .
python -m geo_photo.main
```

**Then organize your photos!** 📸📍

---

## 💬 Feedback

Found a bug? Have a feature idea? Check GitHub Issues or submit a PR!

---

**Happy photo organizing!** 🎊

Made with ❤️ using Python, PyQt5, and geopy.
