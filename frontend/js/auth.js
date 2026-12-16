const form = document.querySelector("form");
form?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const message = document.querySelector("#message");
  const fd = new FormData(form);
  const isSignup = form.id === "signupForm";
  const payload = isSignup
    ? {
        name: fd.get("name"),
        email: fd.get("email"),
        password: fd.get("password"),
      }
    : { email: fd.get("email"), password: fd.get("password") };
  message.textContent = "Please wait…";
  try {
    const r = await fetch(isSignup ? "http://127.0.0.1:8000/api/auth/register" : "http://127.0.0.1:8000/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.detail || "Request failed");
    localStorage.setItem("yc-token", data.access_token);
    localStorage.setItem("yc-user", JSON.stringify(data.user));
    location.href = "/my-trips.html";
  } catch (err) {
    message.textContent = err.message;
    message.style.color = "#b44";
  }
});
