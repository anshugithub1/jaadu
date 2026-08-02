const status = document.getElementById("status");
const messages = document.getElementById("messages");
const screen = document.getElementById("screen");

const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";

const socket = new WebSocket(`${protocol}//${window.location.host}/ws/browser`);

socket.binaryType = "blob";

let currentFrame = null;

// ----------------------------------------------------
// Mouse
// ----------------------------------------------------

let lastMouseEvent = 0;
let sequence = 0;
let suppressNextClick = false;

const MOUSE_INTERVAL_MS = 16;

// ----------------------------------------------------
// Connected
// ----------------------------------------------------

socket.onopen = () => {
  status.textContent = "Connected";

  socket.send(
    JSON.stringify({
      type: "hello",
    }),
  );
};

// ----------------------------------------------------
// Receive
// ----------------------------------------------------

socket.onmessage = (event) => {
  if (typeof event.data !== "string") {
    if (currentFrame) {
      URL.revokeObjectURL(currentFrame);
    }

    currentFrame = URL.createObjectURL(event.data);

    screen.src = currentFrame;

    return;
  }

  const data = JSON.parse(event.data);

  messages.textContent += JSON.stringify(data, null, 2) + "\n\n";
};

// ----------------------------------------------------
// Mouse Move
// ----------------------------------------------------

screen.addEventListener("mousemove", (event) => {
  if (socket.readyState !== WebSocket.OPEN) {
    return;
  }

  const now = performance.now();

  if (now - lastMouseEvent < MOUSE_INTERVAL_MS) {
    return;
  }

  lastMouseEvent = now;

  const rect = screen.getBoundingClientRect();

  let normalizedX = (event.clientX - rect.left) / rect.width;

  let normalizedY = (event.clientY - rect.top) / rect.height;

  normalizedX = Math.max(0, Math.min(1, normalizedX));

  normalizedY = Math.max(0, Math.min(1, normalizedY));

  socket.send(
    JSON.stringify({
      type: "mouse_move",
      seq: sequence++,
      x: normalizedX,
      y: normalizedY,
    }),
  );
});

// ----------------------------------------------------
// Touch (mobile) — translate touch events to mouse ops
// ----------------------------------------------------

// Disable default touch actions on the screen element so touches map directly
// to remote mouse events (prevents double-tap-to-zoom and 300ms click delay).
screen.style.touchAction = "none";

// touchstart -> move cursor then press (mouse_down)
screen.addEventListener(
  "touchstart",
  (event) => {
    if (socket.readyState !== WebSocket.OPEN) return;
    // Allow preventing default behavior; listener must be non-passive.
    event.preventDefault();
    suppressNextClick = true;
    const touch = event.touches[0];
    const rect = screen.getBoundingClientRect();
    let nx = (touch.clientX - rect.left) / rect.width;
    let ny = (touch.clientY - rect.top) / rect.height;
    nx = Math.max(0, Math.min(1, nx));
    ny = Math.max(0, Math.min(1, ny));
    socket.send(
      JSON.stringify({ type: "mouse_move", seq: sequence++, x: nx, y: ny }),
    );
    socket.send(JSON.stringify({ type: "mouse_down" }));
  },
  { passive: false },
);

// touchmove -> throttled mouse_move
screen.addEventListener(
  "touchmove",
  (event) => {
    if (socket.readyState !== WebSocket.OPEN) return;
    event.preventDefault();
    const touch = event.touches[0];
    const rect = screen.getBoundingClientRect();
    let nx = (touch.clientX - rect.left) / rect.width;
    let ny = (touch.clientY - rect.top) / rect.height;
    nx = Math.max(0, Math.min(1, nx));
    ny = Math.max(0, Math.min(1, ny));
    const now = performance.now();
    if (now - lastMouseEvent < MOUSE_INTERVAL_MS) return;
    lastMouseEvent = now;
    socket.send(
      JSON.stringify({ type: "mouse_move", seq: sequence++, x: nx, y: ny }),
    );
  },
  { passive: false },
);

// touchend -> release (mouse_up)
screen.addEventListener(
  "touchend",
  (event) => {
    if (socket.readyState !== WebSocket.OPEN) return;
    event.preventDefault();
    socket.send(JSON.stringify({ type: "mouse_up" }));
    window.setTimeout(() => {
      suppressNextClick = false;
    }, 0);
  },
  { passive: false },
);

screen.addEventListener(
  "touchcancel",
  (event) => {
    if (socket.readyState !== WebSocket.OPEN) return;
    event.preventDefault();
    socket.send(JSON.stringify({ type: "mouse_up" }));
    suppressNextClick = false;
  },
  { passive: false },
);

// ----------------------------------------------------
// Left Click (desktop fallback)
// ----------------------------------------------------

screen.addEventListener("click", (event) => {
  if (suppressNextClick) {
    event.preventDefault();
    event.stopPropagation();
    suppressNextClick = false;
    return;
  }

  if (socket.readyState !== WebSocket.OPEN) {
    return;
  }

  socket.send(
    JSON.stringify({
      type: "left_click",
    }),
  );
});

// ----------------------------------------------------
// Right Click
// ----------------------------------------------------

screen.addEventListener("contextmenu", (event) => {
  event.preventDefault();

  if (socket.readyState !== WebSocket.OPEN) {
    return;
  }

  socket.send(
    JSON.stringify({
      type: "right_click",
    }),
  );
});

// ----------------------------------------------------
// Double Click
// ----------------------------------------------------

screen.addEventListener("dblclick", () => {
  if (socket.readyState !== WebSocket.OPEN) {
    return;
  }

  socket.send(
    JSON.stringify({
      type: "double_click",
    }),
  );
});

// ----------------------------------------------------
// Closed
// ----------------------------------------------------

socket.onclose = () => {
  status.textContent = "Disconnected";
};

// ----------------------------------------------------
// Error
// ----------------------------------------------------

socket.onerror = () => {
  status.textContent = "Error";
};
