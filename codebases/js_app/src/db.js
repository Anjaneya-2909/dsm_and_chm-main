const { clamp } = require("./util");

const store = {};
export function save(k, v) { store[k] = v; }
export function get(k) { return store[k]; }
export { clamp };
