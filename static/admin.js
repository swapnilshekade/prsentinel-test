// Admin console widgets.
const SAFE_REDIRECTS = new Set(["/", "/admin", "/reports"]);

function renderBanner(container, message) {
  const banner = document.createElement("div");
  banner.className = "banner";
  banner.textContent = message;
  container.appendChild(banner);
}

function redirectAfterLogin() {
  const next = new URLSearchParams(window.location.search).get("next");
  window.location.assign(SAFE_REDIRECTS.has(next) ? next : "/");
}

function previewMessages(trustedOrigin) {
  window.addEventListener("message", (event) => {
    if (event.origin !== trustedOrigin) {
      return;
    }
    document.getElementById("preview").textContent = String(event.data);
  });
}

export { renderBanner, redirectAfterLogin, previewMessages };
