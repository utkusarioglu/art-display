import preact from "@preact/preset-vite";
import { defineConfig } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";
import { copyDistToTargets } from "./scripts/vite/copyDistToTargets.mts";

const TARGET_PATH = "/workdir/src/apps/server/src/server/static/index.html";
const dateString = new Date().toISOString().replace(/[:.]/g, "-");
const OUTPUT_FILENAME = "art-display-spa-" + dateString + ".html";

export default defineConfig({
  plugins: [
    preact(),
    viteSingleFile({
      outputFileName: OUTPUT_FILENAME,
    }),
    copyDistToTargets([
      {
        source: OUTPUT_FILENAME,
        target: TARGET_PATH,
      },
    ]),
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
