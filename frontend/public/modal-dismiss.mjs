export function enableModalDismissal(root) {
  let pressedOutside = null;
  function outsideDialog(event) {
    const dialog = event.target;
    if (!dialog.matches?.('dialog[open]')) return null;
    const {left, right, top, bottom} = dialog.getBoundingClientRect();
    return event.clientX < left || event.clientX > right ||
      event.clientY < top || event.clientY > bottom ? dialog : null;
  }
  root.addEventListener('pointerdown', event => {
    pressedOutside = outsideDialog(event);
  });
  root.addEventListener('click', event => {
    const dialog = outsideDialog(event);
    if (dialog && dialog === pressedOutside) dialog.close();
    pressedOutside = null;
  });
}
