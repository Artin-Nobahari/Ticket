import { defineConfig } from "vite";
import { fileURLToPath } from "node:url";
import tailwindcss from "@tailwindcss/vite";

export default defineConfig({
  plugins: [tailwindcss()],

  base: "/static/",

  server: {
    origin: "http://localhost:5173",
    port: 5173,
    strictPort: true,
  },

  build: {
    outDir: fileURLToPath(new URL("./dist", import.meta.url)),

    emptyOutDir: true,

    manifest: "manifest.json",

    rollupOptions: {
      input: {
        app: fileURLToPath(new URL("./src/app.js", import.meta.url)),
      },
    },
  },
});
