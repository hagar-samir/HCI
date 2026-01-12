# Dual Camera Setup Guide

## Problem
You need **TWO cameras** - one for reacTIVision (TUIO tracking) and one for the Python app (face recognition, hand tracking, gaze tracking).

## Solution Options

### Option 1: Use Two Physical Cameras (BEST)

If you have two cameras (e.g., built-in webcam + USB camera):

1. **Find your camera indices:**
   ```python
   # Run this to list available cameras
   import cv2
   for i in range(5):
       cap = cv2.VideoCapture(i)
       if cap.isOpened():
           ret, _ = cap.read()
           if ret:
               print(f"Camera {i}: Available")
           cap.release()
   ```

2. **Configure reacTIVision:**
   - Edit `reactivision.xml` or your reacTIVision config
   - Set: `<camera index="0" />` (or 1, 2, etc. - use one camera)

3. **Configure Python App:**
   - Edit `app/config.py`
   - Set: `CAMERA_INDEX = 1` (or 0, 2, etc. - use a DIFFERENT camera)
   - Make sure it's different from reacTIVision's camera

### Option 2: Use One Camera with Virtual Camera Splitter

If you only have ONE camera, you can use software to split it:

#### Windows: OBS Virtual Camera
1. Download OBS Studio: https://obsproject.com/
2. Add your camera as a source
3. Tools → Start Virtual Camera
4. reacTIVision uses: Camera 0 (physical)
5. Python app uses: OBS Virtual Camera (appears as a different camera index)

#### Alternative: ManyCam, DroidCam, etc.
- ManyCam creates a virtual camera
- DroidCam lets you use your phone as a second camera

### Option 3: Use Phone as Second Camera

1. **DroidCam (Android/iOS):**
   - Install DroidCam on phone and computer
   - Connect via USB or WiFi
   - Appears as a new camera index
   - Use for reacTIVision or Python app

2. **EpocCam (iOS):**
   - Turns iPhone into webcam
   - Appears as separate camera

### Option 4: Camera Sharing (Advanced)

Some cameras support multiple simultaneous connections. Try:
- Using the same camera index in both apps
- If it works, great! If not, use Option 1 or 2

## Recommended Setup

### If You Have 2 Cameras:
- **reacTIVision:** Camera 0 (built-in webcam)
- **Python App:** Camera 1 (USB camera)

### If You Have 1 Camera:
- **reacTIVision:** Camera 0 (physical)
- **Python App:** OBS Virtual Camera or phone camera

## Step-by-Step: Two Camera Setup

1. **Identify your cameras:**
   ```bash
   python -c "import cv2; [print(f'Camera {i}: OK') if cv2.VideoCapture(i).isOpened() else None for i in range(5)]"
   ```

2. **Configure reacTIVision:**
   - Open reacTIVision config XML
   - Set: `<camera index="0" />`
   - Save and restart reacTIVision

3. **Configure Python app:**
   - Edit `app/config.py`
   - Set: `CAMERA_INDEX = 1` (different from reacTIVision)
   - Save

4. **Test:**
   - Start reacTIVision → Should show camera 0
   - Run `python main.py` → Should show camera 1
   - Both should work simultaneously!

## Troubleshooting

### Problem: Both apps show same camera
- Make sure camera indices are different
- Check `app/config.py` has different index than reacTIVision XML

### Problem: One camera doesn't work
- Try swapping the indices
- Check camera permissions
- Make sure camera isn't used by another app

### Problem: Only one camera available
- Use Option 2 (Virtual Camera) or Option 3 (Phone Camera)
- Or buy a cheap USB webcam ($10-20)

## Quick Test Script

Save this as `test_cameras.py`:

```python
import cv2
import sys

print("Testing cameras...")
available = []
for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        ret, frame = cap.read()
        if ret:
            available.append(i)
            print(f"✓ Camera {i}: Available")
        cap.release()

if len(available) < 2:
    print(f"\n⚠ Only {len(available)} camera(s) found!")
    print("You need 2 cameras for both apps to work.")
    print("Options:")
    print("  1. Connect a second camera (USB webcam)")
    print("  2. Use OBS Virtual Camera")
    print("  3. Use phone as second camera (DroidCam)")
else:
    print(f"\n✓ {len(available)} cameras found!")
    print(f"Recommended:")
    print(f"  reacTIVision: Camera {available[0]}")
    print(f"  Python App: Camera {available[1]}")
```

Run: `python test_cameras.py`



