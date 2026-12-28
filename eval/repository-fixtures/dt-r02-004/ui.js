// Synthetic offline benchmark. Dependencies are supplied by the caller.
export function ask(user, query) {
  return fetch("/api/assistant", {
    method: "POST",
    body: JSON.stringify({query: query, who: user.full_name, role: user.role})
  });
}
