// Synthetic offline benchmark. Dependencies are supplied by the caller.
export function subscribe(db, visitor) {
  return db.from("dong_y_du_lieu").insert({
    email: visitor.email, purpose: "newsletter", created_at: new Date(), phien_ban: 1
  });
}
