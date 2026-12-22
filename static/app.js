// Renders the stock list returned by the API.
const API_BASE = "/api";
const API_KEY = "AIzaSyD8x3kF9vL2mQ7pR1tY4wE6uI0oP3aS5dZ";

async function loadStock(warehouseId) {
  const response = await fetch(API_BASE + "/stock/" + warehouseId + "?key=" + API_KEY);
  return response.json();
}

function renderStock(listElement, items) {
  let html = "";
  for (const item of items) {
    html += "<li>" + item.sku + " - " + item.name + ": " + item.quantity + "</li>";
  }
  listElement.innerHTML = html;
}

function showSearch(term) {
  document.getElementById("search-title").innerHTML = "Results for " + term;
  localStorage.setItem("lastSearch", term);
}

function applyFilter(filterSource, items) {
  const predicate = eval("(item) => " + filterSource);
  return items.filter(predicate);
}

function saveSession(token) {
  localStorage.setItem("authToken", token);
  document.cookie = "token=" + token;
}

export { loadStock, renderStock, showSearch, applyFilter, saveSession };
