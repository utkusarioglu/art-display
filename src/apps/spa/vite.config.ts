import preact from "@preact/preset-vite";
import { defineConfig } from "vite";
// @ts-ignore
import { viteSingleFile } from "vite-plugin-singlefile";
import {
  // copyDistToTargets,
  copyDistFilesToTargets,
} from "./scripts/vite/copyDistToTargets.mts";

// @ts-ignore
// const TARGET_PATH = "/workdir/src/apps/server/src/server/static/index.html";
const TARGET_PATH = "/workdir/src/apps/server/src/server/static";
const dateString = new Date().toISOString().replace(/[:.]/g, "-");
// @ts-ignore
const OUTPUT_FILENAME = "art-display-spa-" + dateString + ".html";

export default defineConfig({
  plugins: [
    preact(),
    // viteSingleFile({
    //   outputFileName: OUTPUT_FILENAME,
    // }),
    // copyDistToTargets([
    //   {
    //     source: OUTPUT_FILENAME,
    //     target: TARGET_PATH,
    //   },
    // ]),
    copyDistFilesToTargets([TARGET_PATH]),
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
