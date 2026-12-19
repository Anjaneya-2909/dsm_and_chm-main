// Cycle on purpose: model imports service, service imports model.
import { applyTax } from "./service.js";

export class Order {
  constructor(id, total) { this.id = id; this.total = total; }
  withTax() { return applyTax(this.total); }
}
