// Synthetic offline benchmark. Dependencies are supplied by the caller.
export async function syncSpend(db) {
  const url = "https://graph.facebook.com/v21.0/act_example/insights?fields=spend";
  const res = await fetch(url);
  const stats = await res.json();
  return db.from("config").upsert({key:"ads_spend",value:stats.data[0].spend});
}
