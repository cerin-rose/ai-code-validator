import js from "@eslint/js";

export default [
  js.configs.recommended,
  {
    files: ["src/js/**/*.js"],
    rules: {
      "eqeqeq": "error",        // no == allowed
      "no-eval": "error",        // no eval()
      "no-unused-vars": "warn",
      "no-console": "warn",
      "semi": ["error", "always"],
    },
  },
];
