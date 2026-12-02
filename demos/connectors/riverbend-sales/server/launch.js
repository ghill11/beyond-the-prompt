// Riverbend sales (SQL Server): starts Microsoft's Data API builder (dab) as an MCP server,
// with the read-only config bundled beside this folder, and passes Claude's pipes straight through.
//
// Claude Desktop runs this file with its own Node.js. On Windows it starts dab through cmd.exe,
// because dab installs as a .cmd file, which a program can't start directly.
"use strict";
const { spawn, spawnSync } = require("child_process");
const fs = require("fs");
const os = require("os");
const path = require("path");

const NAME = "riverbend-sales";
const WIN = process.platform === "win32";
const CONFIG = path.join(__dirname, "..", "dab-config.json");
const DAB = process.env.DAB_PATH || (WIN ? path.join(os.homedir(), ".dotnet", "tools", "dab.cmd") : "dab");
const ARGS = ["start", "--mcp-stdio", "role:anonymous", "--config", CONFIG, "--log-level", "error"];

function fail(message) {
  process.stderr.write(NAME + ": " + message + "\n");
  process.exit(1);
}

if (!process.env.RIVERBEND_SQL) {
  fail("no connection string. In Claude, open this extension's settings and fill it in.");
}
if (WIN && !process.env.DAB_PATH && !fs.existsSync(DAB)) {
  fail("Data API builder isn't installed (looked for " + DAB + "). Install the .NET SDK, then run: " +
       "dotnet tool install --global Microsoft.DataApiBuilder");
}

const quote = (a) => '"' + String(a) + '"';
const child = WIN
  ? spawn(process.env.ComSpec || "cmd.exe", ["/d", "/s", "/c", quote([DAB].concat(ARGS).map(quote).join(" "))],
          { stdio: "inherit", windowsVerbatimArguments: true })
  : spawn(DAB, ARGS, { stdio: "inherit" });

child.on("error", (e) => fail(e.message));
child.on("exit", (code) => process.exit(code === null ? 1 : code));

function stop() {
  if (child.exitCode !== null) return;
  if (WIN) spawnSync("taskkill", ["/pid", String(child.pid), "/t", "/f"], { stdio: "ignore" });
  else child.kill("SIGTERM");
}
process.on("SIGINT", () => { stop(); process.exit(0); });
process.on("SIGTERM", () => { stop(); process.exit(0); });
process.on("exit", stop);
