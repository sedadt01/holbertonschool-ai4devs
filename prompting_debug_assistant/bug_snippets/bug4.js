#!/usr/bin/node
// Prices arrive as strings, as they would from an HTML form.
const cart = [
  { name: "Notebook", price: "4.50", quantity: 1 },
  { name: "Pen", price: "1.25", quantity: 4 },
  { name: "Bag", price: "20.00", quantity: 1 },
];

function cartTotal(items) {
  let total = 0;
  for (const item of items) {
    if (item.quantity > 1) {
      total += item.price * item.quantity;
    } else {
      total += item.price;
    }
  }
  return total;
}

console.log("Total:", cartTotal(cart));
