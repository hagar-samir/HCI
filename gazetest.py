"""
Gaze Tracking Test - Standalone test application
Shows camera feed with red dot following gaze and generates heatmap in real-time
"""

import cv2
import numpy as np
import time
import os
from collections import deque

# Import gaze tracking modules
try:
    from app.pupil_tracking import PupilTracker
    from app.reports import log_gaze, heatmap
    import mediapipe as mp
    print("✓ All modules imported successfully")
except ImportError as e:
    print(f"Error importing modules: {e}")
    print("Make sure you're running from the project root directory")
    exit(1)

class GazeTest:
    def __init__(self):
        # Initialize MediaPipe FaceMesh
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5,
            static_image_mode=False
        )
        
        # Initialize PupilTracker
        self.pupil_tracker = PupilTracker()
        print("✓ PupilTracker initialized")
        
        # Initialize camera
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("❌ Error: Could not open camera")
            exit(1)
        
        # Set camera resolution
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
        
        # Get actual resolution
        self.width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        print(f"✓ Camera initialized: {self.width}x{self.height}")
        
        # Gaze history for smoothing
        self.gaze_history = deque(maxlen=8)
        self.smoothed_gaze_point = None
        
        # Heatmap data
        self.heatmap_data = []
        self.heatmap_update_interval = 2.0  # Update heatmap every 2 seconds
        self.last_heatmap_update = time.time()
        
        # Create data directory for heatmaps
        self.data_dir = "data"
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        print("\n" + "="*60)
        print("Gaze Tracking Test - Controls:")
        print("  - Press 'q' to quit")
        print("  - Red dot follows your gaze")
        print("  - Heatmap updates every 2 seconds")
        print("="*60 + "\n")
    
    def draw_red_dot(self, frame, x, y):
        """Draw a red dot at the gaze position"""
        # Draw red dot (4px radius with 2px outline)
        cv2.circle(frame, (int(x), int(y)), 4, (0, 0, 255), -1)  # Red fill
        cv2.circle(frame, (int(x), int(y)), 6, (0, 0, 255), 2)  # Red outline
        return frame
    
    def update_heatmap(self):
        """Generate and save heatmap"""
        if len(self.heatmap_data) < 1:
            return
        
        try:
            # Generate heatmap
            heatmap_path = os.path.join(self.data_dir, "gazetest_heatmap.png")
            success = heatmap(
                out_path=heatmap_path,
                width=self.width,
                height=self.height,
                username="gazetest"
            )
            
            if success:
                print(f"✓ Heatmap updated: {heatmap_path}")
            else:
                print("⚠ Heatmap generation failed (not enough data points)")
        except Exception as e:
            print(f"Error generating heatmap: {e}")
    
    def run(self):
        """Main loop"""
        frame_count = 0
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Failed to read frame")
                break
            
            # Flip frame horizontally (mirror effect)
            frame = cv2.flip(frame, 1)
            
            # Convert BGR to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process with FaceMesh
            results = self.face_mesh.process(rgb_frame)
            
            # Get gaze point
            gaze_x = None
            gaze_y = None
            pupils_located = False
            
            if results.multi_face_landmarks:
                face_landmarks = results.multi_face_landmarks[0].landmark
                
                # Get gaze point from PupilTracker
                gaze_point, pupils_located = self.pupil_tracker.process(face_landmarks, self.width, self.height)
                
                if gaze_point and pupils_located:
                    gx, gy = gaze_point  # Normalized coordinates (0-1)
                    
                    # Debug: Print raw gaze point occasionally
                    if not hasattr(self, '_last_gaze_debug'):
                        self._last_gaze_debug = 0
                    if time.time() - self._last_gaze_debug > 2.0:
                        print(f"DEBUG: Raw gaze point: ({gx:.3f}, {gy:.3f})")
                        self._last_gaze_debug = time.time()
                    
                    # Reverse horizontal coordinate (camera is mirrored)
                    gx_reversed = 1.0 - gx
                    
                    # Clamp to valid range (0-1)
                    gx_reversed = max(0.0, min(1.0, gx_reversed))
                    gy = max(0.0, min(1.0, gy))
                    
                    # Add to gaze history for smoothing
                    self.gaze_history.append((gx_reversed, gy))
                    
                    # Apply exponential weighted moving average for smoothing
                    if len(self.gaze_history) > 0:
                        weights = np.exp(np.linspace(-1, 0, len(self.gaze_history)))
                        weights = weights / weights.sum()
                        
                        smoothed_x = np.sum([p[0] * w for p, w in zip(self.gaze_history, weights)])
                        smoothed_y = np.sum([p[1] * w for p, w in zip(self.gaze_history, weights)])
                        self.smoothed_gaze_point = (smoothed_x, smoothed_y)
                    else:
                        self.smoothed_gaze_point = (gx_reversed, gy)
                    
                    # Convert to pixel coordinates (use full range)
                    gaze_x = int(self.smoothed_gaze_point[0] * self.width)
                    gaze_y = int(self.smoothed_gaze_point[1] * self.height)
                    
                    # Only clamp if way out of bounds (safety check, but allow full range)
                    gaze_x = max(0, min(self.width - 1, gaze_x))
                    gaze_y = max(0, min(self.height - 1, gaze_y))
                    
                    # Check if gaze is stuck at edges (likely invalid tracking)
                    # If at very edge (< 5px or > width-5px), it's probably invalid
                    at_edge = (gaze_x < 5 or gaze_x > self.width - 5 or 
                              gaze_y < 5 or gaze_y > self.height - 5)
                    if at_edge and len(self.gaze_history) > 1:
                        # Skip edge values - use previous smoothed value instead
                        if not hasattr(self, '_last_edge_warning'):
                            self._last_edge_warning = 0
                        if time.time() - self._last_edge_warning > 2.0:
                            print(f"⚠ Gaze at edge - using previous value: ({gaze_x}, {gaze_y})")
                            self._last_edge_warning = time.time()
                        # Use second-to-last value from history (skip the edge value)
                        prev_x, prev_y = list(self.gaze_history)[-2]
                        gaze_x = int(prev_x * self.width)
                        gaze_y = int(prev_y * self.height)
                    
                    # Log gaze data for heatmap (use normalized coordinates for logging)
                    normalized_x = self.smoothed_gaze_point[0]
                    normalized_y = self.smoothed_gaze_point[1]
                    log_gaze("gazetest", normalized_x, normalized_y, "")
                    self.heatmap_data.append((gaze_x, gaze_y))
                else:
                    # Clear gaze history if gaze is lost
                    self.gaze_history.clear()
                    self.smoothed_gaze_point = None
            
            # Draw red dot if gaze is available
            if gaze_x is not None and gaze_y is not None:
                frame = self.draw_red_dot(frame, gaze_x, gaze_y)
                
                # Draw status text with normalized coordinates
                normalized_x = gaze_x / self.width
                normalized_y = gaze_y / self.height
                status_text = f"Gaze: ({int(gaze_x)}, {int(gaze_y)}) | Norm: ({normalized_x:.2f}, {normalized_y:.2f}) | Pupils: {'✓' if pupils_located else '✗'}"
                cv2.putText(frame, status_text, (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                
                # Draw crosshair at gaze position for better visibility
                cv2.line(frame, (gaze_x - 15, gaze_y), (gaze_x + 15, gaze_y), (0, 0, 255), 1)
                cv2.line(frame, (gaze_x, gaze_y - 15), (gaze_x, gaze_y + 15), (0, 0, 255), 1)
            else:
                # No gaze detected
                status_text = "No gaze detected - Keep eyes open and look at camera"
                cv2.putText(frame, status_text, (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            # Update heatmap periodically
            current_time = time.time()
            if current_time - self.last_heatmap_update >= self.heatmap_update_interval:
                self.update_heatmap()
                self.last_heatmap_update = current_time
            
            # Draw frame count and FPS
            frame_count += 1
            fps_text = f"Frame: {frame_count}"
            cv2.putText(frame, fps_text, (10, self.height - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Show frame
            cv2.imshow("Gaze Tracking Test - Press 'q' to quit", frame)
            
            # Check for quit
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        # Cleanup
        self.cap.release()
        cv2.destroyAllWindows()
        
        # Generate final heatmap
        print("\nGenerating final heatmap...")
        self.update_heatmap()
        print("✓ Test complete!")

if __name__ == "__main__":
    try:
        test = GazeTest()
        test.run()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()

