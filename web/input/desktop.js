import { normalizePointerPosition } from "../utils.js";

export class DesktopInput {
  constructor(screen, manager) {
    this.screen = screen;
    this.manager = manager;
  }

  install() {
    // ---------------------------------------------
    // Mouse Move
    // ---------------------------------------------

    this.screen.addEventListener("mousemove", (event) => {
      const { x, y } = normalizePointerPosition(event, this.screen);

      this.manager.move(x, y);
    });

    // ---------------------------------------------
    // Mouse Down
    // ---------------------------------------------

    this.screen.addEventListener("mousedown", (event) => {
      if (event.button !== 0) {
        return;
      }

      this.manager.down();
    });

    // ---------------------------------------------
    // Mouse Up
    // ---------------------------------------------

    window.addEventListener("mouseup", (event) => {
      if (event.button !== 0) {
        return;
      }

      this.manager.up();
    });

    // ---------------------------------------------
    // Wheel
    // ---------------------------------------------

    this.screen.addEventListener(
      "wheel",
      (event) => {
        event.preventDefault();

        this.manager.wheel(event.deltaX, event.deltaY);
      },
      {
        passive: false,
      },
    );

    // ---------------------------------------------
    // Right Click
    // ---------------------------------------------

    this.screen.addEventListener("contextmenu", (event) => {
      event.preventDefault();

      this.manager.rightClick();
    });

    // ---------------------------------------------
    // Double Click
    // ---------------------------------------------

    this.screen.addEventListener("dblclick", () => {
      this.manager.doubleClick();
    });
  }
}
