// Synthetic offline benchmark. Dependencies are supplied by the caller.
export function deliver(recipient) {
  const payload = {to: recipient, subject: "Welcome", text: "Thank you for registering"};
  return fetch("https://api.resend.com/emails", {method: "POST", body: JSON.stringify(payload)});
}
