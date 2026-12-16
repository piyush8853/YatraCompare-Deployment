const token = localStorage.getItem("yc-token"),
  list = document.querySelector("#tripList"),
  msg = document.querySelector("#message");
document.querySelector("#logout")?.addEventListener("click", () => {
  localStorage.removeItem("yc-token");
  localStorage.removeItem("yc-user");
  location.href = "/";
});
async function load() {
  if (!token) {
    list.innerHTML =
      '<div class="empty">Please <a href="/login.html">log in</a> to see saved trips.</div>';
    return;
  }
  try {
    const r = await fetch("/api/trips", {
      headers: { Authorization: `Bearer ${token}` },
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail);
    list.innerHTML = data.length
      ? data
          .map(
            (t) =>
              `<article class="travel-card"><h3>${t.origin} → ${t.destination}</h3><p class="muted">${t.travel_date || "Date not set"} · ${t.category}</p><button class="btn small" onclick="removeTrip(${t.id})">Remove</button></article>`,
          )
          .join("")
      : '<div class="empty">No saved trips yet. Search for a journey to get started.</div>';
  } catch (e) {
    msg.textContent = e.message;
  }
}
async function removeTrip(id) {
  const r = await fetch(`/api/trips/${id}`, {
    method: "DELETE",
    headers: { Authorization: `Bearer ${token}` },
  });
  if (r.ok) load();
}
load();
