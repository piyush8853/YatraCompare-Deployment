const q = new URLSearchParams(location.search);
const origin = q.get("origin") || "Origin",
  destination = q.get("destination") || "Destination";
document.querySelector("#route").textContent = `${origin} → ${destination}`;
document.querySelector("#dateLabel").textContent = q.get("travel_date")
  ? `Travel date: ${q.get("travel_date")}`
  : "";
const category = document.querySelector("#category"),
  sort = document.querySelector("#sort"),
  cards = document.querySelector("#cards");
category.value = q.get("mode") || "all";
async function load() {
  cards.innerHTML = "<p>Loading comparison options…</p>";
  const params = new URLSearchParams({
    origin,
    destination,
    mode: category.value,
    sort: sort.value,
  });
  if (q.get("travel_date")) params.set("travel_date", q.get("travel_date"));
  try {
    const r = await fetch(`http://127.0.0.1:8000/api/search?${params}`);
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "Could not load results");
    if (!data.results.length) {
      cards.innerHTML =
        '<div class="empty">No sample listings for this category.</div>';
      return;
    }
    cards.innerHTML = data.results
      .map(
        (x) =>
          `<article class="travel-card"><div class="card-top"><div><span class="tag">${x.label}</span><h3>${x.name}</h3><p class="muted">${x.provider} · ${x.type.toUpperCase()}</p></div><div class="price">₹${Number(x.price).toLocaleString("en-IN")}</div></div><div class="card-meta"><span>◷ ${x.duration}</span><span>★ ${x.rating}</span><span>${x.features.join(" · ")}</span></div><button class="btn small" type="button" onclick="alert('Sample listing only. No live booking is connected.')">View option →</button></article>`,
      )
      .join("");
  } catch (err) {
    cards.innerHTML = `<div class="empty">${err.message}. Please check that the API is running.</div>`;
  }
}
category.addEventListener("change", load);
sort.addEventListener("change", load);
load();
