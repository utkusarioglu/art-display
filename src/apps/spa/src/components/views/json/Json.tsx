import { refractor } from "refractor/core";
import json from "refractor/json";
import { toJsxRuntime } from "hast-util-to-jsx-runtime";
import { Fragment, jsx, jsxs } from "preact/jsx-runtime";
import type { FC } from "preact/compat";
import "./json.css";

refractor.register(json);

interface JsonProps {
  code: string;
}

export const Json: FC<JsonProps> = ({ code }) => {
  const tree = refractor.highlight(code, "json");

  return toJsxRuntime(tree, {
    Fragment,
    jsx,
    jsxs,
  });
};
