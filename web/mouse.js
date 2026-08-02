import { normalizePointerPosition } from "./utils.js";

const MOUSE_INTERVAL_MS = 16;

export function initializeMouse(screen, sender) {
  let sequence = 0;

  let lastMove = 0;

  let pointerDown = false;

  // ----------------------------------------------------
  // Pointer Move
  // ----------------------------------------------------

  screen.addEventListener("pointermove", (event) => {
    const now = performance.now();

    if (now - lastMove < MOUSE_INTERVAL_MS) {
      return;
    }

    lastMove = now;

    const { x, y } = normalizePointerPosition(event, screen);

    sender.mouseMove(x, y, sequence++);
  });

  // ----------------------------------------------------
  // Pointer Down
  // ----------------------------------------------------

  screen.addEventListener("pointerdown", (event) => {
    screen.setPointerCapture(event.pointerId);

    if (event.pointerType === "mouse") {
      if (event.button !== 0) {
        return;
      }
    }

    pointerDown = true;

    sender.mouseDown();
  });

  // ----------------------------------------------------
  // Pointer Up
  // ----------------------------------------------------

  screen.addEventListener("pointerup", (event) => {
    if (pointerDown) {
      sender.mouseUp();
    }

    pointerDown = false;

    if (screen.hasPointerCapture(event.pointerId)) {
      screen.releasePointerCapture(event.pointerId);
    }
  });

  // ----------------------------------------------------
  // Pointer Cancel
  // ----------------------------------------------------

  screen.addEventListener("pointercancel", (event) => {
    if (pointerDown) {
      sender.mouseUp();
    }

    pointerDown = false;

    if (screen.hasPointerCapture(event.pointerId)) {
      screen.releasePointerCapture(event.pointerId);
    }
  });

  // ----------------------------------------------------
  // Context Menu
  // ----------------------------------------------------

  screen.addEventListener("contextmenu", (event) => {
    event.preventDefault();

    sender.rightClick();
  });

  // ----------------------------------------------------
  // Double Click
  // ----------------------------------------------------

  screen.addEventListener("dblclick", () => {
    sender.doubleClick();
  });

  // ----------------------------------------------------
  // Wheel
  // ----------------------------------------------------

  screen.addEventListener(
    "wheel",
    (event) => {
      event.preventDefault();

      sender.scroll(event.deltaX, event.deltaY);
    },
    {
      passive: false,
    },
  );
}
