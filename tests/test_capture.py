from pathlib import Path

from agent.capture import ScreenCapture

capture = ScreenCapture()

jpeg = capture.capture_frame()

Path("frame.jpg").write_bytes(jpeg)

print("Saved frame.jpg")