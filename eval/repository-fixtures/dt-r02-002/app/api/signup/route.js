// Synthetic offline benchmark. Dependencies are supplied by the caller.
import {deliver} from "../../../lib/mail";
export async function register(req, db) {
  const visitor = await req.json();
  if (!visitor.agreed) return;
  await db.from("dong_y_du_lieu").insert({
    email: visitor.email, phone: visitor.phone, created_at: new Date(), phien_ban: 1, muc_dich: "welcome"
  });
  return deliver(visitor.email);
}
