'use strict';

document.querySelectorAll('[data-copy]').forEach((button) => {
  button.addEventListener('click', async () => {
    const source = document.getElementById(button.dataset.copy);
    const status = document.getElementById('copy-status');
    if (!source || !status) return;
    try {
      await navigator.clipboard.writeText(source.textContent.trim());
      status.textContent = button.dataset.copy === 'clone-command' ? 'Clone command copied.' : 'Migration prompt copied.';
    } catch {
      const selection = window.getSelection();
      if (!selection) {
        status.textContent = 'Clipboard unavailable. Select the text and copy it.';
        return;
      }
      const range = document.createRange();
      range.selectNodeContents(source);
      selection.removeAllRanges();
      selection.addRange(range);
      status.textContent = 'Text selected. Use the Copy command on your device.';
    }
  });
});
