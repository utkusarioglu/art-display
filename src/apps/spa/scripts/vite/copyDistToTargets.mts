import type { PathLike } from "node:fs";
import { type Plugin, type ResolvedConfig } from "vite";
import fs from "node:fs/promises";
import path from "node:path";

export function copyDistFilesToTargets(paths: PathLike[]): Plugin {
  let config: ResolvedConfig;

  return {
    name: "post-build",

    apply: "build",

    configResolved(resolvedConfig) {
      config = resolvedConfig;
    },

    async closeBundle() {
      console.log("Copy dist content to targets plugin:");
      await Promise.all(
        paths.map(async (target) => {
          try {
            fs.rm(path.join(target.toString(), "assets"), {
              recursive: true,
              force: true,
            });
            fs.rm(path.join(target.toString(), "index.html"), { force: true });
          } catch {}
          const src = path.join(config.envDir || "", config.build.outDir);
          fs.cp(src, target.toString(), { recursive: true, force: true });
        }),
      ).then(() => console.log("done"));
    },
  };
}
