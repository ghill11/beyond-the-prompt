// Riverbend reviews (MongoDB): starts MongoDB's official MCP server, read-only, pinned to one version,
// and relays Claude's messages to it. The manifest switches off the tools a demo shouldn't have.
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

const PIPES = ["pipe", "pipe", "pipe"];
const quote = (a) => '"' + String(a) + '"';
const child = WIN
  ? spawn(process.env.ComSpec || "cmd.exe", ["/d", "/s", "/c", quote([NPX].concat(ARGS).map(quote).join(" "))],
          { stdio: PIPES, windowsVerbatimArguments: true })
  : spawn(NPX, ARGS, { stdio: PIPES });

// Relay Claude's messages both ways. Don't hand the child this script's own stdin and stdout: the desktop app's
// built-in Node.js passes messages to this script inside the app, so those aren't real pipes, and a child given
// them hears nothing and quits as soon as it has started (found 2026-12-05).
process.stdin.on("data", (d) => child.stdin.write(d));
process.stdin.on("end", () => child.stdin.end());
child.stdout.on("data", (d) => process.stdout.write(d));
child.stderr.on("data", (d) => process.stderr.write(d));
child.stdin.on("error", () => {});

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
