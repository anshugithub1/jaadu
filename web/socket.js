// ----------------------------------------------------
// Sender
// ----------------------------------------------------

export function createSender(socket) {
  function send(type, payload = {}) {
    if (socket.readyState !== WebSocket.OPEN) {
      return;
    }

    socket.send(
      JSON.stringify({
        type,
        ...payload,
      }),
    );
  }

  return {
    hello() {
      send("hello");
    },

    mouseMove(x, y, seq) {
      send("mouse_move", {
        x,
        y,
        seq,
      });
    },

    mouseDown() {
      send("mouse_down");
    },

    mouseUp() {
      send("mouse_up");
    },

    leftClick() {
      send("left_click");
    },

    rightClick() {
      send("right_click");
    },

    doubleClick() {
      send("double_click");
    },

    scroll(deltaX, deltaY) {
      send("scroll", {
        deltaX,
        deltaY,
      });
    },
  };
}
