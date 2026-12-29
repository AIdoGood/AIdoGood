// Regression test for the contribution meter bars on volunteers.html.
//
// When a project filter is active, each volunteer's commit bar should be
// scaled against the highest commit count within that project, not against
// the highest commit count on the whole site. Otherwise every bar in a
// smaller project renders at the 2% floor width, even for that project's
// top contributor.
//
// This runs the page's own inline script in a minimal DOM stub, picks a
// project filter and reads the rendered bar widths back out of the DOM.
// Run: node scripts/test_volunteers_meter.js
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.dirname(__dirname);
const html = fs.readFileSync(path.join(ROOT, "volunteers.html"), "utf8");
const scripts = [];
const re = /<script>([\s\S]*?)<\/script>/g;
let m;
while ((m = re.exec(html))) scripts.push(m[1]);
const pageScript = scripts.filter(function (s) { return s.indexOf("mergeByPerson") !== -1; })[0];
if (!pageScript) throw new Error("could not find the page's inline script");

// Two volunteers on a small project, one with the only commit; one volunteer
// on a big project with far more commits, so the site-wide max is much
// higher than the small project's own max.
const volunteersData = {
  asOf: "2026-01-01",
  volunteers: [
    { name: "Big Project Star", github: "star", project: "big", commits: 70, issues: 0, prs: 0, last: "2026-01-01" },
    { name: "Small Project Lead", github: "lead", project: "small", commits: 1, issues: 0, prs: 0, last: "2026-01-01" },
    { name: "Small Project Helper", github: "helper", project: "small", commits: 0, issues: 1, prs: 0, last: "2026-01-01" }
  ]
};
const projectsData = [
  { id: "big", title: "Big Project", repo: "x/big" },
  { id: "small", title: "Small Project", repo: "x/small" }
];

function makeElement() {
  return {
    value: "", innerHTML: "", textContent: "", listeners: {},
    addEventListener: function (type, fn) { this.listeners[type] = fn; },
    insertAdjacentHTML: function (_pos, frag) { this.innerHTML += frag; }
  };
}

const elements = {
  "#q": makeElement(), "#proj": makeElement(), "#sort": makeElement(),
  "#rows": makeElement(), "#note": makeElement()
};
elements["#sort"].value = "recent";

const document = {
  querySelector: function (sel) {
    if (!(sel in elements)) throw new Error("unstubbed selector " + sel);
    return elements[sel];
  }
};

function fetch(url) {
  const data = url.indexOf("volunteers.json") === 0 ? volunteersData : projectsData;
  return Promise.resolve({ json: function () { return Promise.resolve(data); } });
}

const context = vm.createContext({ document: document, fetch: fetch, Promise: Promise, Math: Math, Set: Set, console: console });
vm.runInContext(pageScript, context);

function widthFor(name) {
  const rowsHtml = elements["#rows"].innerHTML;
  const rows = rowsHtml.split("<tr>");
  let row;
  for (let i = 0; i < rows.length; i++) { if (rows[i].indexOf(name) !== -1) { row = rows[i]; break; } }
  if (!row) throw new Error("no row rendered for " + name);
  const wm = row.match(/width:(\d+)%/);
  return wm ? Number(wm[1]) : null;
}

function tick() { return new Promise(function (r) { setTimeout(r, 0); }); }

function main() {
  // Let the Promise.all(...).then(...) chain that kicks off the first render() finish.
  return tick().then(tick).then(tick).then(function () {
    // Filter to the small project, as a user would via the dropdown.
    elements["#proj"].value = "small";
    elements["#proj"].listeners.change();

    const leadWidth = widthFor("Small Project Lead");
    console.log("Small Project Lead (1 commit, top of 'small') bar width:", leadWidth + "%");
    if (leadWidth < 90) {
      console.error("FAIL: expected the top contributor of the filtered project to fill the bar (~100%), " +
        "got " + leadWidth + "%. The bar is being scaled against the site-wide max commit count instead of " +
        "the filtered project's own max.");
      process.exit(1);
    }

    // All projects (no filter): the merged view's own max should still be used, unaffected by this fix.
    elements["#proj"].value = "";
    elements["#proj"].listeners.change();
    const starWidth = widthFor("Big Project Star");
    console.log("Big Project Star (70 commits, top of 'All projects') bar width:", starWidth + "%");
    if (starWidth !== 100) {
      console.error("FAIL: expected 100%, got " + starWidth + "%");
      process.exit(1);
    }

    console.log("ok");
  });
}

main().catch(function (e) { console.error(e); process.exit(1); });
