// Copies the website files into the "dist" folder for Amplify
const fs = require("fs");

fs.rmSync("dist", { recursive: true, force: true });
fs.mkdirSync("dist");
for (const name of ["index.html", "style.css", "js"]) {
  fs.cpSync(name, `dist/${name}`, { recursive: true });
}
console.log("Build done");