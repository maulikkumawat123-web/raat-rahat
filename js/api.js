import { API_URL } from "./config.js";

async function request(path, options) {
  const res = await fetch(API_URL + path, options);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || data.message || "Request failed");
  return data;
}

export const getCases = () => request("/cases");

export const createCase = (data) =>
  request("/cases", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

export const updateCase = (id, action) =>
  request(`/cases/${id}/${action}`, { method: "POST" });
