const API = "http://127.0.0.1:8000/api";
const $ = (s) => document.querySelector(s);
const theme = localStorage.getItem("yc-theme") || "light";
document.documentElement.dataset.theme = theme;
if ($("#themeBtn")) $("#themeBtn").textContent = theme === "dark" ? "☀" : "☾";
$("#themeBtn")?.addEventListener("click", () => {
  const next =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = next;
  localStorage.setItem("yc-theme", next);
  $("#themeBtn").textContent = next === "dark" ? "☀" : "☾";
});
let mode = "all";
document.querySelectorAll("#tabs button").forEach((btn) =>
  btn.addEventListener("click", () => {
    document
      .querySelectorAll("#tabs button")
      .forEach((x) => x.classList.remove("selected"));
    btn.classList.add("selected");
    mode = btn.dataset.mode;
  }),
);
const date = $("#travelDate");
if (date) {
  const d = new Date();
  date.value = new Date(d.getTime() - d.getTimezoneOffset() * 60000)
    .toISOString()
    .slice(0, 10);
  date.min = date.value;
}
$("#swap")?.addEventListener("click", () => {
  const a = $("#origin"),
    b = $("#destination");
  [a.value, b.value] = [b.value, a.value];
});
$("#searchForm")?.addEventListener("submit", (e) => {
  e.preventDefault();
  const p = new URLSearchParams({
    origin: $("#origin").value.trim(),
    destination: $("#destination").value.trim(),
    travel_date: date.value,
    mode,
  });
  if (p.get("origin").toLowerCase() === p.get("destination").toLowerCase())
    return alert("Choose two different places.");
  location.href = `results.html?${p}`;
});
