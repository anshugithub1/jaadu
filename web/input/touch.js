import { normalizePointerPosition } from "../utils.js";

const DRAG_THRESHOLD = 8;

export class TouchInput {
  constructor(screen, manager) {
    this.screen = screen;
    this.manager = manager;

    this.startX = 0;
    this.startY = 0;

    this.dragging = false;
  }

  install() {
    this.screen.style.touchAction = "none";
    this.screen.style.userSelect = "none";
    this.screen.style.webkitUserSelect = "none";

    // ---------------------------------------
    // Touch Start
    // ---------------------------------------

    this.screen.addEventListener(
      "touchstart",
      (event) => {
        event.preventDefault();

        const touch = event.touches[0];

        if (!touch) {
          return;
        }

        const { x, y } = normalizePointerPosition(touch, this.screen);

        this.startX = x;
        this.startY = y;

        this.dragging = false;
      },
      {
        passive: false,
      },
    );
    // ---------------------------------------
    // Touch Move
    // ---------------------------------------

    this.screen.addEventListener(
      "touchmove",
      (event) => {
        event.preventDefault();

        const touch = event.touches[0];

        if (!touch) {
          return;
        }

        const { x, y } = normalizePointerPosition(touch, this.screen);

        const dx = Math.abs(x - this.startX);
        const dy = Math.abs(y - this.startY);

        // Still considered a tap.
        if (!this.dragging) {
          if (
            dx < DRAG_THRESHOLD / this.screen.clientWidth &&
            dy < DRAG_THRESHOLD / this.screen.clientHeight
          ) {
            return;
          }

          // Drag starts now.
          this.dragging = true;

          this.manager.down();

          // Send the initial position so the drag
          // starts exactly where the finger began.
          this.manager.move(this.startX, this.startY);
        }

        this.manager.move(x, y);
      },
      {
        passive: false,
      },
    );

    // ---------------------------------------
    // Touch End
    // ---------------------------------------

    this.screen.addEventListener(
      "touchend",
      (event) => {
        event.preventDefault();

        if (this.dragging) {
          const touch = event.changedTouches[0];

          if (touch) {
            const { x, y } = normalizePointerPosition(touch, this.screen);

            this.manager.move(x, y);
          }

          this.manager.up();
        } else {
          // Finger never moved enough.
          // Treat as a normal click.
          this.manager.click();
        }

        this.dragging = false;
      },
      {
        passive: false,
      },
    );

    // ---------------------------------------
    // Touch Cancel
    // ---------------------------------------

    this.screen.addEventListener(
      "touchcancel",
      (event) => {
        event.preventDefault();

        this.manager.cancel();

        this.dragging = false;
      },
      {
        passive: false,
      },
    );
  }
}