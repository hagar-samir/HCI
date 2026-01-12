# TUIO Setup Instructions

## What is TUIO?

TUIO (Tangible User Interface Objects) is a protocol for transmitting touch and fiducial marker data. This application uses reacTIVision to track fiducial markers (printed patterns) and send their positions via TUIO/OSC to the application.

## Step-by-Step Setup

### 1. Download and Install reacTIVision

1. Go to: https://reactivision.sourceforge.net/
2. Download the latest version for your operating system (Windows/Mac/Linux)
3. Extract and run reacTIVision

### 2. Configure reacTIVision

**IMPORTANT:** If you don't see a Settings menu, see `REACTIVISION_SETTINGS_GUIDE.md` for alternative methods.

1. **Open reacTIVision**
2. **Select your camera:**
   - Try **right-clicking** in the reacTIVision window → Settings/Preferences
   - Or look for a **gear icon** or **menu bar** at the top
   - Go to Settings → Video Source
   - Choose your webcam (usually "Default" or your camera name)
   - **Note:** reacTIVision will use this camera, and the app will auto-detect a different camera

3. **Configure TUIO Output:**
   - Go to Settings → TUIO Output (or right-click → TUIO Output)
   - Make sure "TUIO/UDP" is enabled
   - Set the **Host** to: `127.0.0.1` (localhost) or `0.0.0.0` (all interfaces)
   - Set the **Port** to: `3333`
   - Click "Apply" or "OK"
   
   **Note:** If you can't find settings, the defaults (port 3333, host 127.0.0.1) usually work!

4. **Calibrate the camera:**
   - Place a fiducial marker on the table
   - The marker should appear in the reacTIVision window
   - Adjust camera position/lighting so markers are clearly visible

### 3. Print Fiducial Markers

1. **Download fiducial markers:**
   - Go to: https://reactivision.sourceforge.net/files/fiducials.pdf
   - Or search for "reacTIVision fiducial markers PDF"
   - Print the PDF (preferably on white paper, good quality)

2. **Fiducial IDs used in this application:**
   - Fiducial ID 1 → Pepsi
   - Fiducial ID 2 → Chips
   - Fiducial ID 3 → Milk
   - Fiducial ID 4 → Bread
   - Fiducial ID 5 → Chocolate
   - Fiducial ID 6 → Soap

   **Important:** Make sure you use the correct fiducial markers with matching IDs!

### 4. Test TUIO Connection

1. **Run the debug script:**
   ```bash
   python tuio_debug.py
   ```

2. **Place a fiducial marker** under the camera

3. **You should see output** like:
   ```
   /tuio/2Dobj set 12345 1 0.5 0.5 0.0
   /tuio/2Dobj alive 12345
   ```

   If you see this, TUIO is working! Press Ctrl+C to stop.

### 5. Run the Main Application

1. **Make sure reacTIVision is running** and configured correctly
2. **Run the application:**
   ```bash
   python main.py
   ```

3. **Place a fiducial marker** (e.g., ID 1 for Pepsi) under the camera
4. **The application should:**
   - Detect the marker
   - Hide the circular menu
   - Bond the item to your hand (when hand is detected)
   - Follow your hand movement
   - Add to cart when hand moves to cart area
   - Checkout when you show thumbs up

## Troubleshooting

### Problem: Camera conflict (reacTIVision uses camera, app can't access it)

**Solutions:**
1. **The app now auto-detects alternative cameras** - It will try camera 1, 2, 3, etc. if camera 0 is busy
2. **Use a second camera** - If you have multiple cameras, reacTIVision can use one and the app will use another
3. **Work without camera in app** - The app will still work for TUIO even without camera access (face/hand detection won't work, but TUIO will)
4. **Configure camera index** - Edit `app/config.py` and set `CAMERA_INDEX = 1` (or 2, 3, etc.) to use a specific camera

### Problem: Can't find Settings in reacTIVision

**Solutions:**
1. **Right-click** in the reacTIVision window - Settings might be in context menu
2. **Check menu bar** at the top of the window
3. **Try keyboard shortcuts:** Ctrl+P, Ctrl+,, or F10
4. **See detailed guide:** Check `REACTIVISION_SETTINGS_GUIDE.md` for all methods
5. **Use defaults** - reacTIVision usually works with default settings (port 3333)

### Problem: TUIO not working / No markers detected

**Solutions:**
1. **Check reacTIVision is running** - The window should be open
2. **Check camera is working** - You should see video feed in reacTIVision
3. **Check TUIO settings:**
   - Port must be `3333`
   - Host should be `127.0.0.1` or `0.0.0.0`
4. **Check firewall** - Windows Firewall might block UDP port 3333
   - Allow reacTIVision through firewall
   - Or temporarily disable firewall to test
5. **Check camera permissions** - Make sure camera is not used by another app
6. **Try different camera** - Some cameras don't work well with reacTIVision

### Problem: Markers detected but not recognized

**Solutions:**
1. **Check fiducial ID** - Make sure you're using the correct marker ID
2. **Improve lighting** - Good, even lighting helps detection
3. **Check marker quality** - Print should be clear, not blurry
4. **Adjust camera focus** - Make sure markers are in focus
5. **Check marker size** - Markers should be large enough (at least 2-3cm)

### Problem: Application crashes or freezes

**Solutions:**
1. **Check Python version** - Use Python 3.7 or higher
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Check camera index** - If you have multiple cameras, try changing `cam_index=0` to `cam_index=1` in `app/ui.py`

### Problem: Hand not detected / Item not bonding

**Solutions:**
1. **Check lighting** - MediaPipe needs good lighting for hand detection
2. **Show hand clearly** - Make sure your hand is visible in the camera
3. **Check camera view** - The preview window should show your hand
4. **Wait a moment** - Hand detection may take 1-2 seconds

## Network Configuration (Advanced)

If you want to run reacTIVision on a different computer:

1. **Find the IP address** of the computer running the application
2. **In reacTIVision**, set the TUIO Host to that IP address
3. **In the application**, the default is `0.0.0.0` which accepts connections from any interface

## Testing Without reacTIVision

If you don't have reacTIVision set up yet, you can still test the application:
- The application will run but TUIO features won't work
- You can still test face recognition, gaze tracking, and hand gestures
- The menu will remain visible (since no TUIO objects are detected)

## Quick Start Checklist

- [ ] reacTIVision downloaded and installed
- [ ] Camera selected in reacTIVision
- [ ] TUIO output configured (port 3333)
- [ ] Fiducial markers printed
- [ ] `tuio_debug.py` shows TUIO messages
- [ ] Main application runs without errors
- [ ] Markers are detected when placed under camera

## Additional Resources

- reacTIVision Documentation: https://reactivision.sourceforge.net/
- TUIO Protocol: http://www.tuio.org/
- MediaPipe Hands: https://google.github.io/mediapipe/solutions/hands.html

