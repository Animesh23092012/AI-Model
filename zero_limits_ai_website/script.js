const menuBtn = document.getElementById("menuBtn");
const navLinks = document.getElementById("navLinks");
menuBtn.addEventListener("click", () => navLinks.classList.toggle("open"));
navLinks.querySelectorAll("a").forEach(link => link.addEventListener("click", () => navLinks.classList.remove("open")));
document.getElementById("copyCmd").addEventListener("click", async event => {
  const button = event.currentTarget;
  try {
    await navigator.clipboard.writeText("python -m zero_limits_ai");
    button.textContent = "Copied ✓";
  } catch {
    button.textContent = "Copy unavailable";
  }
  setTimeout(() => button.textContent = "Copy command", 1800);
});