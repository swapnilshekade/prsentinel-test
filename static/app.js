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

export { loadStock, renderStock };
