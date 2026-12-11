import preact from "@preact/preset-vite";
import { defineConfig } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";

export default defineConfig({
  plugins: [
    preact(),
    viteSingleFile({
      outputFileName:
        "art-display-" +
        new Date().toISOString().replace(/[:.]/g, "-") +
        ".html",
    }),
  ],
  server: {
    host: true,
    port: 3000,
  },
  preview: {
    host: true,
    port: 3000,
  },
  build: {
    cssCodeSplit: false,
    assetsInlineLimit: 100_000_000,
  },
});
