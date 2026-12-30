import { SERVER_URL } from "../../constants.mts";
import useSwrMutation from "swr/mutation";

const rebootUrl = new URL(SERVER_URL);
rebootUrl.pathname = "sys/reboot";

const shutdownUrl = new URL(SERVER_URL);
shutdownUrl.pathname = "sys/shutdown";

export function useSysCalls() {
  return {
    reboot: () => {
      fetch(rebootUrl);
    },
    shutdown: () => {
      fetch(shutdownUrl);
    },
  };
}

const pullRestartUrl = new URL(SERVER_URL);
pullRestartUrl.pathname = "app/pull-restart";

const restartUrl = new URL(SERVER_URL);
restartUrl.pathname = "app/restart";

export function useAppCalls() {
  return {
    pullRestart: () => {
      fetch(pullRestartUrl);
    },
    restart: () => {
      fetch(restartUrl);
    },
  };
}

interface CallArgs {
  req: string;
}

function useCall(path: string) {
  return useSwrMutation<string, Error, string, CallArgs>(
    path,
    async (path: string, { arg }: { arg: CallArgs }) => {
      const url = new URL(SERVER_URL);
      url.pathname = path;
      url.searchParams.append("status", arg["req"]);
      console.log(arg);
      const response = await fetch(url);
      console.log(response);
      return response.text();
    },
  );
}

export function useDisplayCalls() {
  const display = useCall("/api/display");
  return {
    ...display,
    start: () => display.trigger({ req: "start" }),
    stop: () => display.trigger({ req: "stop" }),
  };
}

export function useMouseCalls() {
  const mouse = useCall("/api/display");
  return {
    ...mouse,
    start: () => mouse.trigger({ req: "start" }),
    stop: () => mouse.trigger({ req: "stop" }),
  };
}
