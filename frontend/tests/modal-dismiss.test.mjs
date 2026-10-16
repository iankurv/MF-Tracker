import test from 'node:test';
import assert from 'node:assert/strict';
import {enableModalDismissal} from '../public/modal-dismiss.mjs';

test('dismisses every dialog on backdrop clicks, preserving inside clicks and drags', () => {
  const handlers = {};
  enableModalDismissal({addEventListener: (type, handler) => handlers[type] = handler});
  const dialog = () => ({
    open: true,
    matches(selector) { return selector === 'dialog[open]' && this.open; },
    getBoundingClientRect: () => ({left: 100, right: 500, top: 100, bottom: 400}),
    close() { this.open = false; }
  });
  const detail = dialog(), research = dialog();
  const send = (type, target, clientX, clientY) => handlers[type]({target, clientX, clientY});
  const inside = {};
  send('pointerdown', detail, 110, 110);
  send('click', detail, 110, 110);
  assert.equal(detail.open, true, 'dialog padding remains inside');
  send('pointerdown', inside, 200, 200);
  send('click', inside, 200, 200);
  assert.equal(detail.open, true, 'content clicks remain inside');
  send('pointerdown', inside, 200, 200);
  send('click', detail, 50, 50);
  assert.equal(detail.open, true, 'dragging out does not dismiss');
  send('pointerdown', detail, 50, 50);
  send('click', research, 50, 50);
  assert.equal(research.open, true, 'press and release must belong to the same dialog');
  for (const modal of [detail, research, dialog()]) {
    send('pointerdown', modal, 50, 50);
    send('click', modal, 50, 50);
    assert.equal(modal.open, false);
  }
});
