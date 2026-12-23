import { useEffect, useState } from "preact/hooks";
import { SERVER_URL } from "../../constants.mts";
import type { FetchState } from "./config.hook.types.mts";

const url = new URL(SERVER_URL);
url.pathname = "api/app/config";

export function useAppConfig() {
  const [state, setState] = useState<FetchState>({
    state: "loaded",
    config: "",
  });

  const updateConfig = (config: string) => {
    setState({
      state: "altered",
      config,
    });
  };

  const submitConfig = async () => {
    console.log("submit", state);
    try {
      const r = await fetch(url, {
        method: "POST",
        headers: {
          "Content-Type": "application/toml",
        },
        body: state.config,
      });
      switch (r.status) {
        case 200:
          setState((c) => ({
            state: "sendSuccess",
            config: c.config,
          }));
          break;
        case 400:
          setState((c) => ({
            state: "malformed",
            config: c.config,
          }));
          break;
        case 500:
          setState((c) => ({
            state: "serverFail",
            config: c.config,
          }));
          setState((c) => ({
            state: "unknown",
            config: c.config,
          }));
      }
    } catch (e) {
      console.log("e", e);
    }
  };

  useEffect(() => {
    fetch(url)
      .then(async (r) => {
        switch (r.status) {
          case 200:
            setState({
              state: "loaded",
              config: await r.text(),
            });
            break;
          case 500:
            setState((c) => ({
              state: "serverFail",
              config: c.config,
            }));
            break;
          default:
            setState((c) => ({
              state: "unknown",
              config: c.config,
            }));
        }
      })
      .catch((e) => console.log(e));
  }, []);

  return {
    state: state.state,
    config: state.config,
    submitConfig,
    updateConfig,
  };
}
