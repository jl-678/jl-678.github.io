(() => {
  const form = document.querySelector('.contact-form');
  const status = document.getElementById('form-status');
  const confirmation = document.getElementById('message-confirmation');
  const button = form.querySelector('button[type="submit"]');
  let sending = false;

  function showStatus(message, state) {
    status.textContent = message;
    status.dataset.state = state;
  }

  form.addEventListener('invalid', () => {
    showStatus('Please complete all required fields and enter a valid email address.', 'error');
  }, true);

  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (sending) return;
    if (!form.reportValidity()) return;

    const data = Object.fromEntries(new FormData(form));
    if (data._honey) {
      showStatus('Unable to send. Please email jay@jlivens.com directly.', 'error');
      return;
    }
    if (['name', 'email', 'subject', 'message'].some((name) => !data[name].trim())) {
      showStatus('Please complete all required fields before sending.', 'error');
      return;
    }
    // AJAX keeps visitors on this page; _next is only for the no-JavaScript fallback.
    delete data._next;

    sending = true;
    button.disabled = true;
    button.textContent = 'Sending…';
    form.setAttribute('aria-busy', 'true');
    showStatus('Sending your message…', 'pending');
    const controller = new AbortController();
    const timeout = setTimeout(() => controller.abort(), 20000);

    try {
      const response = await fetch(form.action.replace('https://formsubmit.co/', 'https://formsubmit.co/ajax/'), {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(data),
        signal: controller.signal
      });
      const result = await response.json();
      // FormSubmit can return HTTP 200 with success: "false", including activation errors.
      if (!response.ok || (result.success !== true && result.success !== 'true')) {
        const detail = typeof result.message === 'string' ? result.message : '';
        showStatus('Your message could not be sent. ' + (detail ? detail + ' ' : '') +
          'Your message is still here. Please try again or email jay@jlivens.com directly.', 'error');
        return;
      }

      form.reset();
      showStatus('Message sent. Thanks for reaching out. Your message was accepted for delivery.', 'success');
      if (typeof confirmation.showModal === 'function') confirmation.showModal();
    } catch (error) {
      showStatus('We could not confirm your message was sent. ' +
        'Your message is still here. Please try again or email jay@jlivens.com directly.', 'error');
    } finally {
      clearTimeout(timeout);
      sending = false;
      button.disabled = false;
      button.textContent = 'Send message';
      form.removeAttribute('aria-busy');
    }
  });
})();
