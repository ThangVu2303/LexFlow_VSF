// Synthetic offline benchmark. Dependencies are supplied by the caller.
export async function fetchTraffic(reportDay, db) {
  const filters = {startDate: reportDay, endDate: reportDay, dimensions: ["page","query"]};
  const res = await fetch("https://searchconsole.googleapis.com/webmasters/v3/sites/example.org/searchAnalytics/query", {
    method: "POST", body: JSON.stringify(filters)
  });
  const data = await res.json();
  for (const item of data.rows) {
    await db.from("seo_theo_truy_van").insert({url:item.keys[0], truy_van:item.keys[1],
      vi_tri:item.position, clicks:item.clicks, impressions:item.impressions});
  }
}
