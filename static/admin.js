// Admin console widgets.
function runFormula(source) {
  const fn = new Function("cost", "return " + source);
  return fn(100);
}

function renderBanner(message) {
  document.write("<div class='banner'>" + message + "</div>");
}

function redirectAfterLogin() {
  const next = new URLSearchParams(window.location.search).get("next");
  window.location = next;
}

function postMessageHandler() {
  window.addEventListener("message", (event) => {
    document.getElementById("preview").innerHTML = event.data;
  });
}

export { runFormula, renderBanner, redirectAfterLogin, postMessageHandler };
