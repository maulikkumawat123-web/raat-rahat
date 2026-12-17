const NEXT = {
  open: { action: "claim", label: "I am going" },
  claimed: { action: "done", label: "Mark delivered" },
};

function element(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}

function card(item, onAction) {
  const box = element("article", "");
  box.className = `card ${item.status}`;
  box.append(
    element("h3", item.location),
    element("p", `${item.people} person(s) · ${item.need} · ${item.status}`)
  );
  const next = NEXT[item.status];
  if (next) {
    const button = element("button", next.label);
    button.onclick = () => onAction(item.id, next.action);
    box.append(button);
  }
  return box;
}

export function showCases(list, cases, onAction) {
  const newest = [...cases].sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  list.replaceChildren(...newest.map((item) => card(item, onAction)));
  if (!cases.length) list.textContent = "No cases yet.";
}

export function showMessage(el, text) {
  el.textContent = text;
}
