# reacTIVision Camera Configuration Guide

## Quick Setup: Use Different Camera

### Method 1: Edit XML File Directly (Easiest)

1. **Find your reacTIVision config file:**
   - Usually located in: `%APPDATA%\reacTIVision\` (Windows)
   - Or in the reacTIVision installation folder
   - Look for: `reactivision.xml` or `config.xml`

2. **Edit the camera tag:**
   ```xml
   <camera index="1" />
   ```
   - Change `index="1"` to use camera 1 (second camera)
   - Change to `index="2"` for third camera, etc.
   - Use `index="0"` for first camera (default)

3. **Save and restart reacTIVision**

### Method 2: Use Camera Configuration File

1. **Copy `camera.xml`** to your reacTIVision folder

2. **Edit `reactivision.xml`** and add:
   ```xml
   <camera config="camera.xml" />
   ```

3. **Edit `camera.xml`** and set:
   ```xml
   <device index="1" />
   ```

### Method 3: Specify Camera by Name

If you know your camera's device name:

```xml
<camera>
    <device name="USB Camera" />
</camera>
```

## Finding Your Camera Index

### Windows:
1. Open **Device Manager** (Win+X → Device Manager)
2. Expand **"Cameras"** or **"Imaging devices"**
3. Count the cameras (0 = first, 1 = second, etc.)

### Or use Python to list cameras:
```python
import cv2
for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f"Camera {i}: Available")
        cap.release()
```

## Recommended Setup for This Project

Since the Python app will try to use camera 0 first, then auto-detect others:

1. **Set reacTIVision to use camera 1:**
   ```xml
   <camera index="1" />
   ```

2. **Or set the Python app to use camera 1:**
   - Edit `app/config.py`
   - Set: `CAMERA_INDEX = 1`

3. **Or let reacTIVision use camera 0 and app auto-detect:**
   - reacTIVision: `<camera index="0" />` (or no camera tag = default)
   - Python app: `CAMERA_INDEX = None` (auto-detect)

## Testing Camera Selection

1. **Start reacTIVision** with your config
2. **Check the video feed** - it should show the correct camera
3. **Run the Python app** - it should detect a different camera
4. **Both should work simultaneously!**

## Troubleshooting

### Problem: reacTIVision shows wrong camera
- Check the `index` value in the XML
- Try different index values (0, 1, 2, 3)
- Restart reacTIVision after changing config

### Problem: No video in reacTIVision
- Camera might be in use by another app
- Try a different camera index
- Check camera permissions

### Problem: Both apps use same camera
- Make sure reacTIVision XML has `<camera index="1" />` (or different from app)
- Or set Python app to use camera 1 in `app/config.py`

## Example Configurations

### reacTIVision uses Camera 1, App uses Camera 0:
**reactivision.xml:**
```xml
<camera index="1" />
```

**app/config.py:**
```python
CAMERA_INDEX = 0
```

### reacTIVision uses Camera 0, App auto-detects:
**reactivision.xml:**
```xml
<camera index="0" />
<!-- or no camera tag = default -->
```

**app/config.py:**
```python
CAMERA_INDEX = None  # Auto-detect
```

### Both use different specific cameras:
**reactivision.xml:**
```xml
<camera index="2" />
```

**app/config.py:**
```python
CAMERA_INDEX = 1
```



