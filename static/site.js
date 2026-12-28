// Phone menu. Without JavaScript the button stays hidden and the links show.
const menuButton = document.querySelector(".menu-button");
const navLinks = document.querySelector(".nav-links");
menuButton.hidden = false;
navLinks.classList.add("collapsible");
menuButton.addEventListener("click", () => {
  const open = navLinks.classList.toggle("open");
  menuButton.setAttribute("aria-expanded", String(open));
});

// Contact form. The thank-you panel shows only after the form service has
// confirmed the message; anything else keeps the text and says it wasn't sent.
const form = document.getElementById("contact-form");
if (form) {
  const button = form.querySelector("button[type=submit]");
  const error = document.getElementById("form-error");
  const sent = document.getElementById("form-sent");
  const endpoint = form.getAttribute("action");

  const showError = (message) => {
    error.textContent = message;
    error.hidden = false;
  };

  const send = async () => {
    const response = await fetch(endpoint, {
      method: "POST",
      body: new FormData(form),
      headers: { Accept: "application/json" },
      signal: AbortSignal.timeout(20000),
    });
    // A wrong address can still answer 200 with a web page, so insist on JSON
    // that doesn't report a failure.
    const reply = await response.json();
    if (!response.ok || !reply || reply.ok === false || reply.success === false || reply.error || reply.errors) {
      throw new Error("The form service did not accept the message");
    }
  };

  button.disabled = false;
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    error.hidden = true;
    if (!endpoint) {
      showError("Your message was not sent: this form isn’t connected yet. What you typed is still here.");
      return;
    }
    button.disabled = true;
    button.textContent = "Sending…";
    try {
      await send();
      form.reset();
      form.hidden = true;
      sent.hidden = false;
      sent.focus();
    } catch {
      showError("Sorry, I couldn’t confirm that your message was sent. What you typed is still here, so please try again.");
    } finally {
      button.disabled = false;
      button.textContent = "Send message";
    }
  });

  document.getElementById("send-another").addEventListener("click", () => {
    sent.hidden = true;
    form.hidden = false;
    form.elements.name.focus();
  });
}
