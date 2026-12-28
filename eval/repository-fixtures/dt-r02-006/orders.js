// Synthetic offline benchmark. Dependencies are supplied by the caller.
export async function extractOrders(db) {
  const {data: records} = await db.from("tin_nhan_chat").select("from_name,noi_dung");
  const content = records.map(row => row.from_name + ": " + row.noi_dung).join("\n");
  const res = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST", body: JSON.stringify({system:"Parse orders", messages:[{role:"user",content}]})
  });
  const orders = await res.json();
  await db.from("don_tu_chat").upsert(orders);
}
