"""
Test script to find available cameras
Run this to see which cameras are available for use
"""
import cv2

print("=" * 50)
print("Camera Detection Test")
print("=" * 50)
print("\nTesting cameras 0-4...\n")

available = []
for i in range(5):
    try:
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret and frame is not None:
                height, width = frame.shape[:2]
                available.append(i)
                print(f"✓ Camera {i}: Available ({width}x{height})")
            else:
                print(f"✗ Camera {i}: Opens but can't read frames")
            cap.release()
        else:
            print(f"✗ Camera {i}: Not available")
    except Exception as e:
        print(f"✗ Camera {i}: Error - {e}")

print("\n" + "=" * 50)
if len(available) == 0:
    print("⚠ No cameras found!")
    print("Make sure:")
    print("  • Camera is connected")
    print("  • Camera drivers are installed")
    print("  • Camera is not used by another app")
elif len(available) == 1:
    print(f"⚠ Only 1 camera found (Camera {available[0]})")
    print("\nYou need 2 cameras for both apps to work simultaneously.")
    print("\nSolutions:")
    print("  1. Connect a second USB camera")
    print("  2. Use OBS Virtual Camera (see CAMERA_SETUP_GUIDE.md)")
    print("  3. Use phone as second camera (DroidCam/EpocCam)")
    print("\nCurrent setup:")
    print(f"  • reacTIVision: Use Camera {available[0]}")
    print(f"  • Python App: Use Camera {available[0]} (will conflict!)")
else:
    print(f"✓ {len(available)} cameras found!")
    print("\nRecommended configuration:")
    print(f"  • reacTIVision: Camera {available[0]}")
    print(f"  • Python App: Camera {available[1]}")
    print("\nTo configure:")
    print(f"  1. reacTIVision XML: <camera index=\"{available[0]}\" />")
    print(f"  2. app/config.py: CAMERA_INDEX = {available[1]}")
print("=" * 50)



