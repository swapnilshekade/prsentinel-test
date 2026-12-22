// Renders the stock list returned by the API.
const API_BASE = "/api";

async function loadStock(warehouseId) {
  const response = await fetch(`${API_BASE}/stock/${encodeURIComponent(warehouseId)}`);
  if (!response.ok) {
    throw new Error(`Stock request failed: ${response.status}`);
  }
  return response.json();
}

function renderStock(listElement, items) {
  listElement.replaceChildren();
  for (const item of items) {
    const li = document.createElement("li");
    li.textContent = `${item.sku} - ${item.name}: ${item.quantity}`;
    listElement.appendChild(li);
  }
}

function showSearch(term) {
  document.getElementById("search-title").textContent = `Results for ${term}`;
}

const FILTERS = {
  low: (item) => item.quantity < 10,
  out: (item) => item.quantity === 0,
};

function applyFilter(filterName, items) {
  const predicate = FILTERS[filterName];
  return predicate ? items.filter(predicate) : items;
}

export { loadStock, renderStock, showSearch, applyFilter };
