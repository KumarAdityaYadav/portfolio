const root = document.documentElement;
const button = document.querySelector("#theme");
let theme = "dark";
try {
  const saved = localStorage.getItem("portfolio-theme");
  if (saved === "light" || saved === "dark") theme = saved;
} catch {}
function apply() {
  root.dataset.theme = theme;
  button?.setAttribute("aria-pressed", String(theme === "light"));
}
apply();
button?.addEventListener("click", () => {
  theme = theme === "dark" ? "light" : "dark";
  apply();
  try { localStorage.setItem("portfolio-theme", theme); } catch {}
});
