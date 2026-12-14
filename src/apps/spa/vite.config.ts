import preact from "@preact/preset-vite";
import type { PathLike } from "node:fs";
import { defineConfig, type Plugin } from "vite";
import { viteSingleFile } from "vite-plugin-singlefile";
import fs from "node:fs/promises";

interface CopyFile {
  source: PathLike;
  target: PathLike;
}

export function copyDistToTarget(files: CopyFile[]): Plugin {
  return {
    name: "post-build",

    apply: "build",

    async closeBundle() {
      console.log("Build is over.");

      await Promise.all(
        files.map(({ source, target }) => {
          console.log(`${source} => ${target}`);
          return fs.copyFile(source, target);
        }),
      ).then(() => console.log("done"));
    },
  };
}

const TARGET_PATH = "/workdir/src/apps/server/src/server/static";
const OUTPUT_FILENAME =
  "art-display-" + new Date().toISOString().replace(/[:.]/g, "-") + ".html";

export default defineConfig({
  plugins: [
    preact(),
    viteSingleFile({
      outputFileName: OUTPUT_FILENAME,
    }),
    copyDistToTarget([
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
