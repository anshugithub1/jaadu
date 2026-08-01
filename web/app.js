const status = document.getElementById("status");
const messages = document.getElementById("messages");
const screen = document.getElementById("screen");

const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";

const socket = new WebSocket(`${protocol}//${window.location.host}/ws/browser`);

// We receive JSON and Binary
socket.binaryType = "blob";

let currentFrame = null;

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
  // ---------------- Binary Frame ----------------

  if (typeof event.data !== "string") {
    if (currentFrame) {
      URL.revokeObjectURL(currentFrame);
    }

    currentFrame = URL.createObjectURL(event.data);

    screen.src = currentFrame;

    return;
  }

  // ---------------- JSON ----------------

  const data = JSON.parse(event.data);

  messages.textContent += JSON.stringify(data, null, 2) + "\n\n";
};



//-------------------------------------------------------------

// socket.onmessage = async (event) => {
//   // ---------------- Binary JPEG ----------------

//   if (event.data instanceof Blob) {
//     if (currentFrame !== null) {
//       URL.revokeObjectURL(currentFrame);
//     }

//     currentFrame = URL.createObjectURL(event.data);

//     screen.src = currentFrame;

//     return;
//   }

//   // ---------------- JSON ----------------

//   const data = JSON.parse(event.data);

//   messages.textContent += JSON.stringify(data, null, 2) + "\n\n";
// };

// // ----------------------------------------------------
// // Closed
// // ----------------------------------------------------

// socket.onclose = () => {
//   status.textContent = "Disconnected";
// };

// // ----------------------------------------------------
// // Error
// // ----------------------------------------------------

// socket.onerror = () => {
//   status.textContent = "Error";
// };
