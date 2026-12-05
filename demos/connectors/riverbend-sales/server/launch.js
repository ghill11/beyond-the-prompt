// Riverbend sales (SQL Server): starts Microsoft's Data API builder (dab) as an MCP server,
// with the read-only config bundled beside this folder, and relays Claude's messages to it.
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

const PIPES = ["pipe", "pipe", "pipe"];
const quote = (a) => '"' + String(a) + '"';
const child = WIN
  ? spawn(process.env.ComSpec || "cmd.exe", ["/d", "/s", "/c", quote([DAB].concat(ARGS).map(quote).join(" "))],
          { stdio: PIPES, windowsVerbatimArguments: true })
  : spawn(DAB, ARGS, { stdio: PIPES });

// Relay Claude's messages both ways. Don't hand the child this script's own stdin and stdout: the desktop app's
// built-in Node.js passes messages to this script inside the app, so those aren't real pipes, and a child given
// them hears nothing and quits as soon as it has started (found 2026-12-05).
process.stdin.on("data", (d) => child.stdin.write(d));
process.stdin.on("end", () => child.stdin.end());
child.stdout.on("data", (d) => process.stdout.write(d));
child.stderr.on("data", (d) => process.stderr.write(d));
child.stdin.on("error", () => {});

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
