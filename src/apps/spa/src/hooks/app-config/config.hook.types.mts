export type FetchState =
  | FetchStateUnloaded
  | FetchStateMalformed
  | FetchStateSendSuccess
  | FetchStateServerFail
  | FetchStateLoaded
  | FetchStateUnknown
  | FetchStateAltered;

interface FetchStateUnloaded {
  state: "unloaded";
  config: "";
}

interface FetchStateLoaded {
  state: "loaded";
  config: string;
}

interface FetchStateAltered {
  state: "altered";
  config: string;
}

interface FetchStateMalformed {
  state: "malformed";
  config: string;
}

interface FetchStateSendSuccess {
  state: "sendSuccess";
  config: string;
}

interface FetchStateServerFail {
  state: "serverFail";
  config: string;
}

interface FetchStateUnknown {
  state: "unknown";
  config: string;
}
