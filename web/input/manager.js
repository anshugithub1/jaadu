
const MOVE_INTERVAL_MS = 16;

export class InputManager {
  constructor(screen, sender) {
    this.screen = screen;
    this.sender = sender;

    this.sequence = 0;

    this.lastMoveTime = 0;

    this.isPointerDown = false;
  }

  // ====================================================
  // Pointer State
  // ====================================================
  down() {
    if (this.isPointerDown) {
      return;
    }

    this.isPointerDown = true;

    this.sender.mouseDown();
  }

  click() {
    this.sender.leftClick();
  }

  up() {
    if (!this.isPointerDown) {
      return;
    }

    this.isPointerDown = false;

    this.sender.mouseUp();
  }

  cancel() {
    this.up();
  }

  // ====================================================
  // Movement
  // ====================================================

  move(x, y) {
    const now = performance.now();

    if (now - this.lastMoveTime < MOVE_INTERVAL_MS) {
      return;
    }

    this.lastMoveTime = now;

    this.sender.mouseMove(x, y, this.sequence++);
  }

  // ====================================================
  // Extra Actions
  // ====================================================

  wheel(deltaX, deltaY) {
    this.sender.scroll(deltaX, deltaY);
  }

  rightClick() {
    this.sender.rightClick();
  }

  doubleClick() {
    this.sender.doubleClick();
  }
}
