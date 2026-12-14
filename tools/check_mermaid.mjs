#!/usr/bin/env node
/*
 * The System Map's diagram, through Mermaid's own parser (Combat Close-out
 * Decomposition COD6 (2); CO-T2).
 *
 *     node tools/check_mermaid.mjs                      # the System Map
 *     node tools/check_mermaid.mjs path/to/other.md     # any Markdown file
 *
 * Every ```mermaid block in the file is cut out and given to
 * `mermaid.parse()` under jsdom. A careful reader and balanced brackets
 * missed a diagram that did not render at all (System Map Rev 2); only the
 * real parser found it (BACKLOG *Runnable seam checker for the System Map*).
 * The tool reports and never gates: nothing in the game or the suite runs it.
 *
 * STATUS (CO-T2 STOPP 0, 4)
 * -------------------------
 *   0  every block parses
 *   1  a block does not parse; the parser's own message is printed as it
 *      stands, under the line where the block opens. Its "line N" counts
 *      the block's lines without its %% comment lines, which Mermaid
 *      removes before it parses, so it is not turned into a line of the
 *      file here; the stretch of text it quotes is what finds the place.
 *   2  nothing could be tried: no file, no block in it, a Node older than
 *      jsdom accepts, no `npm`, an install that failed (no network?), or a
 *      package that would not load
 * With no Node at all the script never starts: the shell's own
 * `node: command not found`, status 127, is the answer.
 *
 * THE PACKAGES (CO-T2 STOPP 0, 1-2)
 * ---------------------------------
 * Pinned below, and never added to the repository: each run installs them
 * into a fresh directory under the system's temporary directory and removes
 * it afterwards, even when the parse fails or the run is interrupted. Only
 * the two packages are pinned; their own dependencies follow the ranges
 * the packages give, and there is no lock file. npm's own cache (~/.npm)
 * is what makes a second run quick. To move a version, change it here, in
 * a commit of its own, and run the map through it.
 *
 * The file is read and its blocks found before anything is installed, so a
 * file with no block is answered at once and without the network.
 */

import { spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { tmpdir } from "node:os";
import { dirname, join, relative, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const MERMAID = "12.4.1";
const JSDOM = "31.3.0";
// jsdom 31.3.0's own `engines.node`, the stricter of the two packages'.
const NODE_RANGE = "^22.22.2 || ^24.15.0 || >=26.0.0";

const PARSES = 0;
const BROKEN = 1;
const CANNOT = 2;

const REPO = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const DEFAULT_MAP = join(REPO, "docs", "PolishedWorld_System_Map.md");

const OPEN = /^```mermaid\s*$/;
const CLOSE = /^```\s*$/;

function say(line) {
  process.stdout.write(line + "\n");
}

function complain(line) {
  process.stderr.write("check_mermaid: " + line + "\n");
}

/** True when `version` ("22.23.5") lies inside NODE_RANGE. */
function nodeIsSupported(version) {
  const [major, minor, patch] = version.split(".").map(Number);
  const atLeast = (m, p) => minor > m || (minor === m && patch >= p);
  if (major === 22) return atLeast(22, 2);
  if (major === 24) return atLeast(15, 0);
  return major >= 26;
}

/**
 * The file's mermaid blocks, each with the line of its opening fence
 * (counted from 1), and the fence line of a block that is never closed.
 */
function findBlocks(text) {
  const lines = text.split(/\r?\n/);
  const blocks = [];
  let open = null;
  let body = [];
  lines.forEach((line, i) => {
    if (open === null) {
      if (OPEN.test(line)) {
        open = i + 1;
        body = [];
      }
    } else if (CLOSE.test(line)) {
      blocks.push({ line: open, body: body.join("\n") });
      open = null;
    } else {
      body.push(line);
    }
  });
  return { blocks, unclosed: open };
}

/** Install the pinned packages into `dir`; null when done, else why not. */
function install(dir) {
  writeFileSync(
    join(dir, "package.json"),
    JSON.stringify({ name: "check-mermaid-run", private: true }) + "\n",
  );
  const run = spawnSync(
    "npm",
    [
      "install",
      "--no-audit",
      "--no-fund",
      "--no-package-lock",
      "--loglevel=error",
      `mermaid@${MERMAID}`,
      `jsdom@${JSDOM}`,
    ],
    { cwd: dir, encoding: "utf8" },
  );
  if (run.error && run.error.code === "ENOENT") {
    return { why: "`npm` was not found on the PATH; it comes with Node" };
  }
  if (run.error) {
    return { why: `npm could not be started: ${run.error.message}` };
  }
  if (run.signal) {
    return { why: `npm was stopped by ${run.signal}`, signal: run.signal };
  }
  if (run.status !== 0) {
    // npm puts its error code and the reason first; a stack trace follows.
    const head = (run.stderr || "").trim().split("\n").slice(0, 4).join("\n");
    return {
      why:
        `could not install mermaid@${MERMAID} and jsdom@${JSDOM}` +
        " -- is the npm registry reachable?" +
        (head ? "\nnpm said:\n" + head : ""),
    };
  }
  return null;
}

/** Load jsdom and mermaid from `dir`; returns mermaid. */
async function load(dir) {
  const requireThere = createRequire(join(dir, "package.json"));
  const { JSDOM: Dom } = requireThere("jsdom");
  const dom = new Dom("<!doctype html><html><body></body></html>");
  globalThis.window = dom.window;
  globalThis.document = dom.window.document;
  const entry = requireThere.resolve("mermaid");
  const { default: mermaid } = await import(pathToFileURL(entry).href);
  return mermaid;
}

async function check(path, dir) {
  const shown = relative(process.cwd(), path) || path;

  let text;
  try {
    text = readFileSync(path, "utf8");
  } catch (err) {
    complain(`cannot read ${shown}: ${err.code || err.message}`);
    return CANNOT;
  }

  const { blocks, unclosed } = findBlocks(text);
  if (blocks.length === 0 && unclosed === null) {
    complain(`no \`\`\`mermaid block in ${shown}; nothing to parse`);
    return CANNOT;
  }

  const failed = install(dir);
  if (failed) {
    complain(failed.why);
    if (failed.signal) process.exitCode = 130;
    return CANNOT;
  }

  let mermaid;
  try {
    mermaid = await load(dir);
  } catch (err) {
    complain(
      `mermaid@${MERMAID} or jsdom@${JSDOM} would not load after the ` +
        `install: ${err.message}`,
    );
    return CANNOT;
  }

  let status = PARSES;
  for (const block of blocks) {
    try {
      const result = await mermaid.parse(block.body);
      say(
        `${shown}:${block.line}: mermaid block parses ` +
          `(${result.diagramType}, mermaid ${MERMAID})`,
      );
    } catch (err) {
      const message = String(err && err.message ? err.message : err);
      say(
        `${shown}:${block.line}: the mermaid block at line ${block.line} ` +
          `does not parse (mermaid ${MERMAID}); the parser counts its lines ` +
          "without the block's %% comment lines:",
      );
      say(message.replace(/^/gm, "    "));
      status = BROKEN;
    }
  }
  if (unclosed !== null) {
    say(
      `${shown}:${unclosed}: a \`\`\`mermaid block opens here and is never ` +
        "closed",
    );
    status = BROKEN;
  }
  return status;
}

async function main(args) {
  if (!nodeIsSupported(process.versions.node)) {
    complain(
      `Node ${process.versions.node} is outside what jsdom@${JSDOM} ` +
        `accepts: ${NODE_RANGE}`,
    );
    return CANNOT;
  }
  if (args.length > 1) {
    complain("usage: node tools/check_mermaid.mjs [FILE.md]");
    return CANNOT;
  }
  const path = args.length === 1 ? resolve(args[0]) : DEFAULT_MAP;

  const dir = mkdtempSync(join(tmpdir(), "check-mermaid-"));
  const clean = () => rmSync(dir, { recursive: true, force: true });
  const interrupted = (signal, code) => {
    clean();
    complain(`interrupted by ${signal}; ${dir} removed`);
    process.exit(code);
  };
  process.once("SIGINT", () => interrupted("SIGINT", 130));
  process.once("SIGTERM", () => interrupted("SIGTERM", 143));
  try {
    return await check(path, dir);
  } finally {
    clean();
  }
}

const status = await main(process.argv.slice(2));
if (process.exitCode === undefined) process.exitCode = status;
