// Synthetic offline benchmark. Dependencies are supplied by the caller.
export async function transcribe(audio, mime) {
  const payload = {contents: [{role: "user", parts: [
    {inline_data: {mime_type: mime, data: audio}},
    {text: "Transcribe the recording"}
  ]}]};
  const res = await fetch("https://generativelanguage.googleapis.com/v1beta/models/gemini:generateContent", {
    method: "POST", body: JSON.stringify(payload)
  });
  return res.json();
}
