import type { PathLike } from "node:fs";
import { type Plugin, type ResolvedConfig } from "vite";
import fs from "node:fs/promises";
import path from "node:path";

// interface CopyFile {
//   source: PathLike;
//   target: PathLike;
// }

// export function copyDistToTargets(files: CopyFile[]): Plugin {
//   let config: ResolvedConfig;

//   return {
//     name: "post-build",

//     apply: "build",

//     configResolved(resolvedConfig) {
//       config = resolvedConfig;
//     },

//     async closeBundle() {
//       console.log("Copy dist to targets plugin:");
//       await Promise.all(
//         files.map(({ source, target }) => {
//           const src = path.join(
//             config.envDir || "",
//             config.build.outDir,
//             source.toString(),
//           );
//           console.log(`  ${src} => ${target}`);
//           return fs.copyFile(src, target);
//         }),
//       ).then(() => console.log("done"));
//     },
//   };
// }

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
          fs.rmdir(path.join(target.toString(), "assets"));
          fs.rm(path.join(target.toString(), "index.html"));
          const src = path.join(
            config.envDir || "",
            config.build.outDir,
            // source.toString(),
          );
          for await (const p of fs.glob(path.join(src, "**"))) {
            const rel = path.relative(src, p);
            console.log("COPY:", p, "=>", path.join(target.toString(), rel));
            fs.cp(p, rel);
          }
          // console.log(`  ${src} => ${target}`);
          // return fs.copyFile(src, target);
        }),
      ).then(() => console.log("done"));
    },
  };
}
