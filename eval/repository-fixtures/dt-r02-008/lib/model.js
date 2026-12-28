// Synthetic offline benchmark. Dependencies are supplied by the caller.
const api = "https://api.anthropic.com/v1/messages";
export function generate(messages, system) {
  return fetch(api, {
    method: "POST",
    body: JSON.stringify({messages, system})
  });
}
