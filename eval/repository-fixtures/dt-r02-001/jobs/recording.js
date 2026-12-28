// Synthetic offline benchmark. Dependencies are supplied by the caller.
import {transcribe} from "../lib/transcribe";
export async function assess(call, storage) {
  const recording = await storage.download(call.file_path);
  const audio = Buffer.from(recording).toString("base64");
  const transcript = await transcribe(audio, "audio/mp4");
  const messages = [{role: "user", content: transcript}];
  return fetch("https://api.anthropic.com/v1/messages", {
    method: "POST", body: JSON.stringify({messages})
  });
}
