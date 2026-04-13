const BASE_URL = "/api/clientes";

async function fetchJSON(url, options = {}) {
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: res.statusText }));
    throw new Error(err.detail || "Error en la solicitud");
  }
  if (res.status === 204) return null;
  return res.json();
}

const api = {
  listar: () => fetchJSON(`${BASE_URL}/`),
  buscar: (q) => fetchJSON(`${BASE_URL}/buscar?q=${encodeURIComponent(q)}`),
  obtener: (id) => fetchJSON(`${BASE_URL}/${id}`),
  crear: (data) => fetchJSON(`${BASE_URL}/`, { method: "POST", body: JSON.stringify(data) }),
  actualizar: (id, data) => fetchJSON(`${BASE_URL}/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  eliminar: (id) => fetchJSON(`${BASE_URL}/${id}`, { method: "DELETE" }),
};
