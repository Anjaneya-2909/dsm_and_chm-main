import { Order } from "./model";
import { save } from "./db.js";

export function applyTax(amount) { return Math.round(amount * 1.15); }

export function placeOrder(id, total) {
  const order = new Order(id, total);
  save(id, order.withTax());
  return order;
}
