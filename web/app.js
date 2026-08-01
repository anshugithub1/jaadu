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
// Left Click
// ----------------------------------------------------

screen.addEventListener("click", () => {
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
