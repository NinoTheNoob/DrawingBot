import cv2
import keyboard
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.001  # Smooth, steady drawing speed


def auto_draw(image_path, target_width=380):
  img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
  if img is None:
    print(f"Could not load {image_path}")
    return

  # 1. Keep left/right and top margins, but let the bottom go all the way to h_orig (1.0)
  h_orig, w_orig = img.shape
  top = int(h_orig * 0.06)
  bottom = h_orig  # <-- Removed the bottom crop!
  left = int(w_orig * 0.12)
  right = int(w_orig * 0.88)
  cropped = img[top:bottom, left:right]

  # 2. Resize cleanly with high-quality interpolation
  h, w = cropped.shape
  target_height = int(h * (target_width / w))
  resized = cv2.resize(
      cropped, (target_width, target_height), interpolation=cv2.INTER_AREA
  )

  # 3. Clean threshold for crisp black lines on white background
  _, thresh = cv2.threshold(resized, 180, 255, cv2.THRESH_BINARY_INV)

  # 4. Extract contours
  contours, _ = cv2.findContours(
      thresh, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE
  )

  valid_contours = [c for c in contours if len(c) >= 6]
  valid_contours.sort(key=lambda c: cv2.boundingRect(c)[1])

  print(f"Armed with {len(valid_contours)} high-detail strokes!")
  print("Hover your mouse at the top-left of the canvas and press 'l'!")
  keyboard.wait("l")

  start_x, start_y = pyautogui.position()
  print("Drawing full image including the bottom...")

  for contour in valid_contours:
    pts = contour[::2]
    if len(pts) < 2:
      continue

    first_x, first_y = pts[0][0]
    pyautogui.moveTo(start_x + first_x, start_y + first_y)
    pyautogui.mouseDown()

    for point in pts[1:]:
      px, py = point[0]
      pyautogui.moveTo(start_x + px, start_y + py)

    pyautogui.mouseUp()

  print("Masterpiece complete!")


# === CONFIGURATION ===
auto_draw("monalisa.jpg", target_width=380)
