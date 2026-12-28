// Synthetic offline benchmark. Dependencies are supplied by the caller.
export async function POST(req) {
  const {who, role, query} = await req.json();
  const system = "Employee: " + who + " (" + role + ")";
  const payload = {system, messages: [{role: "user", content: query}]};
  return fetch("https://api.anthropic.com/v1/messages", {
    method: "POST", body: JSON.stringify(payload)
  });
}
