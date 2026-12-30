import { SERVER_URL } from "../../constants.mts";
import useSwr from "swr";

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

const MOUSE_PATH = "api/mouse";

export function useMouseCalls() {
  return {
    start: () => {
      const mouseUrl = new URL(SERVER_URL);
      mouseUrl.pathname = MOUSE_PATH;
      mouseUrl.searchParams.append("status", "start");
      return useSwr(mouseUrl);
    },
    stop: () => {
      const mouseUrl = new URL(SERVER_URL);
      mouseUrl.pathname = MOUSE_PATH;
      mouseUrl.searchParams.append("status", "stop");
      return useSwr(mouseUrl);
    },
  };
}

const DISPLAY_PATH = "api/mouse";

export function useDisplayCalls() {
  return {
    start: () => {
      const displayUrl = new URL(SERVER_URL);
      displayUrl.pathname = DISPLAY_PATH;
      displayUrl.searchParams.append("status", "start");
      return useSwr(displayUrl);
    },
    stop: () => {
      const displayUrl = new URL(SERVER_URL);
      displayUrl.pathname = DISPLAY_PATH;
      displayUrl.searchParams.append("status", "stop");
      return useSwr(displayUrl);
    },
  };
}
