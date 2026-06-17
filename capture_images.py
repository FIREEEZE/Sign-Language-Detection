import cv2
import os
import time

# ---------------- User settings ----------------
gesture_name = "I_Love_You"          # e.g., "hello", "thanks", "A", "B"
base_dir = "dataset"             # where to store images
timer_seconds = 1                # countdown length for hands-free capture
jpeg_quality = 95                # saved JPEG quality (1-100)
cam_index = 0                    # camera device index (0/1)

# ---------------- Setup paths ----------------
output_dir = os.path.join(base_dir, gesture_name)
os.makedirs(output_dir, exist_ok=True)
print(os.path.abspath(output_dir))

# ---------------- Init camera ----------------
cap = cv2.VideoCapture(cam_index)
if not cap.isOpened():
    raise RuntimeError(f"Could not open camera index {cam_index}. Try 0/1 or check permissions.")

print(f"[INFO] Capturing images for gesture: {gesture_name}")
print("[INFO] Keys: 'c' manual capture | 't' start timer | 'q' quit")

count = 0

# Timer state
counting = False
t_start = 0.0

def save_frame(frame, out_dir, label, idx=None):
    """Save a frame with timestamp or index; returns path."""
    ts = time.strftime("%Y%m%d_%H%M%S")
    suffix = f"_{idx}" if idx is not None else f"_{ts}"
    img_path = os.path.join(out_dir, f"{label}{suffix}.jpg")
    ok = cv2.imwrite(img_path, frame, [cv2.IMWRITE_JPEG_QUALITY, jpeg_quality])
    if ok:
        print(f"[SAVED] {img_path}")
    else:
        print(f"[WARN] Failed to save {img_path}")
    return img_path

while True:
    ret, frame = cap.read()
    if not ret:
        print("[WARN] Frame not read; stopping.")
        break

    # Draw simple HUD
    hud = f"Gesture: {gesture_name} | Count: {count} | Timer: {'ON' if counting else 'OFF'}"
    cv2.putText(frame, hud, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    # If counting, show countdown
    if counting:
        remain = max(0, timer_seconds - int(time.time() - t_start))
        cv2.putText(frame, str(remain), (40, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 2.0, (0, 255, 0), 3)
        # When countdown hits 0, auto-capture once
        if remain == 0:
            save_frame(frame, output_dir, gesture_name, idx=count)
            count += 1
            counting = False  # stop the timer until user presses 't' again

    cv2.imshow("Capture Gesture - 'c'=capture 't'=timer 'q'=quit", frame)

    # Keep GUI responsive and poll keys
    key = cv2.waitKey(1) & 0xFF

    # Manual capture
    if key == ord('c'):
        save_frame(frame, output_dir, gesture_name, idx=count)
        count += 1

    # Start hands-free countdown
    elif key == ord('t'):
        if not counting:
            counting = True
            t_start = time.time()

    # Quit
    elif key == ord('q') or key == 27:
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
