// Riverbend reviews (MongoDB): starts MongoDB's official MCP server, read-only, pinned to one version,
// and passes Claude's pipes straight through. The manifest switches off the tools a demo shouldn't have.
//
// Claude Desktop runs this file with its own Node.js. The server itself comes through npx, which needs
// Node.js installed on the computer. On Windows npx is a .cmd file, so it starts through cmd.exe.
"use strict";
const { spawn, spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const NAME = "riverbend-reviews";
const WIN = process.platform === "win32";
const ARGS = ["-y", "mongodb-mcp-server@3.4.0", "--readOnly"];

function fail(message) {
  process.stderr.write(NAME + ": " + message + "\n");
  process.exit(1);
}

// On Windows, find npx.cmd's full path: a .cmd file started by a quoted bare name, found through
// PATH, works out its own folder wrongly and can't find npm.
function findOnPath(name) {
  for (const dir of (process.env.PATH || process.env.Path || "").split(path.delimiter)) {
    const full = path.join(dir.replace(/"/g, ""), name);
    if (dir && fs.existsSync(full)) return full;
  }
  return null;
}
const NPX = WIN ? findOnPath("npx.cmd") : "npx";

if (!process.env.MDB_MCP_CONNECTION_STRING) {
  fail("no connection string. In Claude, open this extension's settings and fill it in.");
}
if (!NPX) {
  fail("npx isn't on the PATH. Install Node.js from https://nodejs.org/ and restart Claude.");
}

const quote = (a) => '"' + String(a) + '"';
const child = WIN
  ? spawn(process.env.ComSpec || "cmd.exe", ["/d", "/s", "/c", quote([NPX].concat(ARGS).map(quote).join(" "))],
          { stdio: "inherit", windowsVerbatimArguments: true })
  : spawn(NPX, ARGS, { stdio: "inherit" });

child.on("error", (e) => fail(e.message + ". Is Node.js installed? https://nodejs.org/"));
child.on("exit", (code) => process.exit(code === null ? 1 : code));

function stop() {
  if (child.exitCode !== null) return;
  if (WIN) spawnSync("taskkill", ["/pid", String(child.pid), "/t", "/f"], { stdio: "ignore" });
  else child.kill("SIGTERM");
}
process.on("SIGINT", () => { stop(); process.exit(0); });
process.on("SIGTERM", () => { stop(); process.exit(0); });
process.on("exit", stop);
