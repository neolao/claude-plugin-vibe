module.exports = {
  root: true,
  parserOptions: { ecmaVersion: 2022, sourceType: "module" },
  plugins: ["import"],
  extends: ["eslint:recommended", "plugin:import/recommended"],
  rules: { "import/no-unresolved": "off" },
};
