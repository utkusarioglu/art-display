import {
  useAppCalls,
  useDisplayCalls,
  useMouseCalls,
  useSysCalls,
} from "../../../hooks/app-n-sys/app-n-sys.mts";
import style from "./app.module.css";

export const SysControl = () => {
  const { reboot, shutdown } = useSysCalls();
  return (
    <div>
      <button className={style.button} onClick={reboot}>
        SYS/Reboot
      </button>
      <button className={style.button} onClick={shutdown}>
        SYS/Shutdown
      </button>
    </div>
  );
};

export const AppControl = () => {
  const { pullRestart, restart } = useAppCalls();
  return (
    <div>
      <button className={style.button} onClick={restart}>
        APP/Restart
      </button>
      <button className={style.button} onClick={pullRestart}>
        APP/Pull & Restart
      </button>
    </div>
  );
};

export const DisplayControl = () => {
  const display = useDisplayCalls();
  return (
    <div>
      <button
        disabled={display.isMutating}
        className={style.button}
        onClick={() => display.start()}
      >
        DISPLAY/Start
      </button>
      <button
        disabled={display.isMutating}
        className={style.button}
        onClick={() => display.stop()}
      >
        DISPLAY/Stop
      </button>
    </div>
  );
};

export const MouseControl = () => {
  const mouse = useMouseCalls();
  return (
    <div>
      <button className={style.button} onClick={() => mouse.start()}>
        MOUSE/Start
      </button>
      <button className={style.button} onClick={() => mouse.stop()}>
        MOUSE/Stop
      </button>
    </div>
  );
};

export const App = () => {
  return (
    <>
      <MouseControl />
      <DisplayControl />
      <AppControl />
      <SysControl />
    </>
  );
};
