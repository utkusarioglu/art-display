import { useEffect, useState } from "preact/hooks";
import { useLocation, useSearchParams } from "wouter-preact";
import { useDeferredValue } from "preact/compat";

class Args {
  public static serialize(args: string | null): string {
    if (args === null) return "";
    const entries = args
      .split("\n")
      .map((v) => v.split(":").map((a) => a.trim()))
      .filter(([k, _]) => k !== "")
      .map(([k, v]) => [k, v === undefined ? "" : v]);

    if (entries.length === 0) return "";
    return JSON.stringify(Object.fromEntries(entries));
  }

  public static parse(args: string | null): string {
    if (args === null) return "";
    const p = JSON.parse(args);
    return Object.entries<string>(p)
      .map(([k, v]) => [k, v ? v : ""])
      .map((v) => v.map((e) => e.trim()))
      .filter(([k, _]) => k !== "")
      .map(([k, v]) => `${k}: ${v}`)
      .join("\n");
  }
}

interface NameSerializeProps {
  drop?: boolean;
  view?: boolean;
}

interface NameParsed {
  parts: string[];
  drop: boolean;
  view: boolean;
}

class Name {
  public static serialize(
    name: NameParsed,
    props?: NameSerializeProps,
  ): string {
    const parts = name.parts.map((v) => v.trim());
    if (name.drop) {
      if (props?.drop === false) {
        parts.splice(-1, 0);
      }
    } else {
      if (props?.drop === true) {
        parts.splice(-1, 0, "DROP");
      }
    }

    if (name.view) {
      if (props?.view === false) {
        parts.splice(-1, 1, parts.at(-1)!.slice(-2, -1));
      }
    } else {
      if (props?.view === true) {
        parts.splice(-1, 1, `${parts.at(-1)}_v`);
      }
    }
    return parts.join("/");
  }

  public static parse(name: string | null): NameParsed {
    if (name === null)
      return {
        parts: [],
        drop: false,
        view: false,
      };
    const parts = name.split("/");
    let drop = false;
    let view = false;
    if (parts.at(-2) === "DROP") {
      drop = true;
    }
    if (parts.at(-1)?.endsWith("_v")) {
      view = true;
    }
    return {
      parts,
      drop,
      view,
    };
  }
}

class Params {
  public static serialize(
    serializedName: string,
    serializedArgs: string,
  ): string {
    const entries = [
      ["name", serializedName],
      ["param", serializedArgs],
    ].filter((v) => v[1]);
    if (entries.length === 0) return "";
    const paramsStr = entries.map(([k, v]) => `${k}=${v}`).join("&");
    return "?" + paramsStr;
  }
}

class CustomUrl {
  public static parse(serializedName: string, serializedArgs: string) {
    const paramsStr = Params.serialize(serializedName, serializedArgs);
    const url = `${window.location.pathname}${paramsStr}`;
    return url;
  }
}

export function useSqlQueryInput() {
  const [search] = useSearchParams();
  const [, navigate] = useLocation();
  const [name, setName] = useState(Name.parse(search.get("name")));
  const [args, setArgs] = useState(Args.parse(search.get("param")));
  const [disabled, setDisabled] = useState(false);
  const dName = useDeferredValue(name);
  const dArgs = useDeferredValue(args);
  const serializedArgs = Args.serialize(dArgs);
  const serializedName = Name.serialize(dName);

  useEffect(() => {
    navigate(CustomUrl.parse(serializedName, serializedArgs), {
      replace: true,
    });
  }, [serializedName, serializedArgs]);

  return {
    name: serializedName,
    setName: (n: string) => {
      setName(Name.parse(n));
    },
    args,
    setArgs,
    disabled,
    refresh: () => {
      setDisabled(true);
      const r = { replace: true };
      const dropNView = Name.serialize(dName, { drop: true, view: true });
      navigate(CustomUrl.parse(dropNView, serializedArgs), r);

      setTimeout(() => {
        const view = Name.serialize(dName, { drop: false, view: true });
        navigate(CustomUrl.parse(view, serializedArgs), r);
      }, 1000);

      setTimeout(() => {
        navigate(CustomUrl.parse(serializedName, serializedArgs), r);
        setDisabled(false);
      }, 2000);
    },
  };
}
