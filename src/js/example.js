// Drop your AI-generated JavaScript code here.
// This file is a placeholder to demo the validator.

function add(a, b) {
  return a + b;
}

function greet(name) {
  // Intentional lint issue: using == instead of ===
  if (name == null) {
    return "Hello, world!";
  }
  return `Hello, ${name}!`;
}

module.exports = { add, greet };
