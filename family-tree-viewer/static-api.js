import { loadTreeData } from "./data-loader.js";

// Start loading the tree before app.js is fetched and compiled; app.js awaits this promise and
// reports a failure. The handled copy keeps an early failure from being logged as unhandled.
window.__treePromise = loadTreeData();
window.__treePromise.catch(() => {});

await import("./app.js");
