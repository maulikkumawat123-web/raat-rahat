import { createCase, getCases, updateCase } from "./api.js";
import { showCases, showMessage } from "./ui.js";

const form = document.querySelector("#report-form");
const list = document.querySelector("#cases");
const message = document.querySelector("#message");

async function refresh() {
  showCases(list, await getCases(), handleAction);
}

async function run(task, success) {
  try {
    await task();
    showMessage(message, success);
  } catch (error) {
    showMessage(message, error.message);
  }
  await refresh().catch(() => showMessage(message, "Could not load cases."));
}

function handleAction(id, action) {
  run(() => updateCase(id, action), "Case updated.");
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = Object.fromEntries(new FormData(form));
  run(async () => {
    await createCase(data);
    form.reset();
  }, "Report sent. Thank you!");
});

run(async () => {}, "");
