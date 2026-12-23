import {
  useAppCalls,
  useSysCalls,
} from "../../../hooks/app-n-sys/app-n-sys.mts";
import style from "./app.module.css";

export const SysControl = () => {
  const { reboot, shutdown } = useSysCalls();
  return (
    <div>
      <button className={style.button} onClick={reboot}>
        Reboot
      </button>
      <button className={style.button} onClick={shutdown}>
        Shutdown
      </button>
    </div>
  );
};

export const AppControl = () => {
  const { pullRestart, restart } = useAppCalls();
  return (
    <div>
      <button className={style.button} onClick={restart}>
        Restart
      </button>
      <button className={style.button} onClick={pullRestart}>
        Pull & Restart
      </button>
    </div>
  );
};
