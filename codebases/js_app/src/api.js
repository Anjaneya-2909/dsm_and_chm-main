import { placeOrder } from "./service.js";
import { clamp } from "./util.js";

export function create(id, total) {
  return placeOrder(id, clamp(total, 0, 1e9));
}
