# reacTIVision Settings Guide

## Problem: No Settings Panel Visible

Different versions of reacTIVision have different interfaces. Here's how to find settings in each version:

## Method 1: Right-Click Menu (Most Common)

1. **Right-click anywhere** in the reacTIVision window
2. Look for a context menu with options like:
   - "Settings" or "Preferences"
   - "Video Source"
   - "TUIO Output"
   - "Configuration"

## Method 2: Menu Bar

1. Look at the **top of the reacTIVision window**
2. Check for menus like:
   - **File** → Settings/Preferences
   - **Edit** → Preferences
   - **Options** → Settings
   - **Tools** → Configuration

## Method 3: Keyboard Shortcuts

Try these keyboard shortcuts:
- **Ctrl+P** or **Cmd+P** (Preferences)
- **Ctrl+,** or **Cmd+,** (Settings)
- **F10** or **F12** (Menu toggle)

## Method 4: Configuration File (Advanced)

If you can't find the GUI settings, you can edit the configuration file directly:

### Windows:
- Location: `%APPDATA%\reacTIVision\` or in the reacTIVision installation folder
- Look for: `config.xml` or `settings.ini`

### Mac:
- Location: `~/Library/Application Support/reacTIVision/`
- Look for: `config.xml` or `settings.ini`

### Linux:
- Location: `~/.reactivision/` or `/etc/reactivision/`
- Look for: `config.xml` or `settings.ini`

### Configuration File Format:

Look for these settings and edit them:

```xml
<!-- For XML format -->
<tuio>
  <host>127.0.0.1</host>
  <port>3333</port>
  <enabled>true</enabled>
</tuio>
```

Or in INI format:
```ini
[tuio]
host=127.0.0.1
port=3333
enabled=true
```

## Method 5: Command Line Arguments

Some versions support command-line arguments:

```bash
reactivision --tuio-host 127.0.0.1 --tuio-port 3333
```

## Method 6: Different reacTIVision Versions

### reacTIVision 1.5+ (Modern Version)
- Usually has a **gear icon** or **settings button** in the toolbar
- Or right-click → "Settings"

### reacTIVision 1.4 and earlier
- Often uses **right-click menu**
- Or check the **system tray icon** (bottom-right on Windows)

### TUIO Simulator (Alternative)
If reacTIVision doesn't work, you can use:
- **TUIO Simulator** - A simpler alternative
- **TouchOSC** - For mobile devices
- **OSCulator** - For routing OSC messages

## Quick Setup Without Settings Panel

If you absolutely cannot find settings, try this workaround:

1. **Use TUIO Simulator instead:**
   - Download: https://github.com/mkalten/TUIO11_Simulator
   - Or use a Python script to send TUIO messages

2. **Use a different reacTIVision version:**
   - Try the **Java version** (older but more GUI options)
   - Or the **C++ version** (newer, may have different UI)

3. **Check reacTIVision documentation:**
   - Visit: https://reactivision.sourceforge.net/
   - Look for version-specific instructions

## Alternative: Use TUIO Without reacTIVision Settings

You can test TUIO connection without configuring reacTIVision:

1. **Run the debug script:**
   ```bash
   python tuio_debug.py
   ```

2. **If reacTIVision is sending TUIO messages**, you'll see them even without configuring settings (default port is usually 3333)

3. **The application will work** - it listens on port 3333 by default, which is reacTIVision's default port

## Camera Conflict Solution

Since reacTIVision uses the camera, the application will:
- **Auto-detect an alternative camera** (camera 1, 2, etc.)
- **Or work without camera** (TUIO will still work, but face/hand detection won't)

The application is now configured to:
1. Try camera index 0 first
2. If that fails, automatically try cameras 1, 2, 3, 4
3. If no camera works, continue without camera (TUIO still works)

## Testing TUIO Without Camera

You can test if TUIO is working even without camera access:

1. **Start reacTIVision** (it will use the camera)
2. **Run the application:**
   ```bash
   python main.py
   ```
3. **Place a fiducial marker** under reacTIVision's camera
4. **Check the application** - it should detect the marker via TUIO even if the app's camera preview doesn't work

## Still Can't Find Settings?

1. **Check reacTIVision version:**
   - Look in Help → About
   - Or check the download page for version info

2. **Try different reacTIVision builds:**
   - Windows: Try both 32-bit and 64-bit versions
   - Try the "portable" version vs installed version

3. **Contact reacTIVision support:**
   - Forum: https://sourceforge.net/projects/reactivision/forums
   - Or check GitHub issues if using a newer version

## Default Settings (Usually Work)

Most reacTIVision versions use these defaults:
- **TUIO Port:** 3333
- **TUIO Host:** 127.0.0.1 (localhost)
- **Protocol:** TUIO/UDP

So if you can't find settings, **the application should work with default settings** - just make sure reacTIVision is running!



