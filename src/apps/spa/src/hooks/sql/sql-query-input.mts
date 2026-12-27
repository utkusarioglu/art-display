import { useEffect, useState } from "preact/hooks";
import { useLocation, useSearchParams } from "wouter-preact";
import { useDeferredValue } from "preact/compat";

class Args {
  public static serialize(args: string | null): string {
    if (args === null) return "";
    const p = Object.fromEntries(
      args
        .split("\n")
        .map((v) => v.split(":").map((a) => a.trim()))
        .map(([k, v]) => [k, v === undefined ? "" : v]),
    );
    return JSON.stringify(p);
  }

  public static parse(args: string | null): string {
    if (args === null) return "";
    const p = JSON.parse(args);
    return Object.entries<string>(p)
      .map(([k, v]) => [k, v ? v : ""])
      .map((v) => v.map((e) => e.trim()))
      .map(([k, v]) => `${k}: ${v}`)
      .join("\n");
  }
}

class Name {
  public static serialize(name: string | null): string {
    if (name === null) return "";
    return name.trim();
  }

  public static parse(name: string | null): string {
    if (name === null) return "";
    return name;
  }
}

export function useSqlQueryInput() {
  const [search] = useSearchParams();
  const [, navigate] = useLocation();
  const [name, setName] = useState(Name.parse(search.get("name")));
  const [args, setArgs] = useState(Args.parse(search.get("param")));
  const dName = useDeferredValue(name);
  const dArgs = useDeferredValue(args);
  const serializedArgs = Args.serialize(dArgs);
  const serializedName = Name.serialize(dName);

  useEffect(() => {
    const params = {
      name: serializedName,
      param: serializedArgs,
    };
    const paramsStr = Object.entries(params)
      .map(([k, v]) => `${k}=${v}`)
      .join("&");
    const url = `${window.location.pathname}?${paramsStr}`;
    navigate(url, { replace: true });
  }, [serializedName, serializedArgs]);

  return {
    name,
    setName,
    args,
    setArgs,
  };
}
