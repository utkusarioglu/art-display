import { SERVER_URL } from "../../constants.mts";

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
