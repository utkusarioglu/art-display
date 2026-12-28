import preact from "@preact/preset-vite";
import { defineConfig } from "vite";
import { copyDistFilesToTargets } from "./scripts/vite/copyDistToTargets.mts";

const TARGET_PATH = "/workdir/src/apps/server/src/server/static";

export default defineConfig({
  plugins: [preact(), copyDistFilesToTargets([TARGET_PATH])],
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
