export function normalizePointerPosition(event, element) {
  const rect = element.getBoundingClientRect();

  let x = (event.clientX - rect.left) / rect.width;
  let y = (event.clientY - rect.top) / rect.height;

  x = Math.max(0, Math.min(1, x));
  y = Math.max(0, Math.min(1, y));

  return {
    x,
    y,
  };
}
