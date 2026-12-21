import fs from "node:fs";
import path from "node:path";

const NETLISTS_DIR = path.resolve("netlists");
const OUT_DIR = path.resolve("apps/editor/public/gallery");

fs.mkdirSync(OUT_DIR, { recursive: true });

const entries = [];
if (fs.existsSync(NETLISTS_DIR)) {
  for (const folder of fs.readdirSync(NETLISTS_DIR)) {
    const dirPath = path.join(NETLISTS_DIR, folder);
    if (!fs.statSync(dirPath).isDirectory()) continue;
    const files = fs.readdirSync(dirPath);
    const spiceFile = files.find((f) => f.endsWith(".sp") || f.endsWith(".cir"));
    const jsonFile = files.find((f) => f.endsWith(".json"));
    if (spiceFile || jsonFile) {
      const id = folder.toLowerCase().replace(/[^a-z0-9-_]/g, "-");
      const payload = {
        id,
        title: folder.replace(/[-_]/g, " "),
        license: "CC0-1.0 / Open Fixture",
        spice: spiceFile ? fs.readFileSync(path.join(dirPath, spiceFile), "utf8") : null,
        project: jsonFile ? JSON.parse(fs.readFileSync(path.join(dirPath, jsonFile), "utf8")) : null,
      };
      fs.writeFileSync(path.join(OUT_DIR, `${id}.json`), JSON.stringify(payload, null, 2));
      entries.push({ id: payload.id, title: payload.title, hasProject: Boolean(jsonFile) });
    }
  }
}
fs.writeFileSync(path.join(OUT_DIR, "index.json"), JSON.stringify({ circuits: entries }, null, 2));
console.log(`Generated static gallery with ${entries.length} circuits.`);
