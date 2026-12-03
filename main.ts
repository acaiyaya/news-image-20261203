import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const png = readFileSync(new URL("./entry.png", import.meta.url));
const signature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
if (
  png.length < 33 ||
  !png.subarray(0, 8).equals(signature) ||
  png.readUInt32BE(8) !== 13 ||
  png.toString("ascii", 12, 16) !== "IHDR"
) {
  throw new Error("entry.png has no valid PNG header");
}

const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
console.log(`entry.png: ${png.length.toLocaleString("en-US")} bytes, ${width} × ${height} px`);
if (png.length > 1_048_576 || width > 1024 || height > 1024) {
  console.warn("entry.png exceeds the 1,048,576-byte or 1024 × 1024 limit");
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outputDir, { recursive: true });
writeFileSync(join(outputDir, "entry.png"), png);
