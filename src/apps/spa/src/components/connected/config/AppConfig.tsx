import { useAppConfig } from "../../../hooks/app-config/config.hook.mts";
import {
  useAppCalls,
  useSysCalls,
} from "../../../hooks/app-n-sys/app-n-sys.mts";
import style from "./config.module.css";

export const AppConfig = () => {
  const {
    state,
    config,
    submitConfig: update,
    setState: setConfig,
  } = useAppConfig();
  return (
    <>
      <form className={style.form} onSubmit={(e) => e.preventDefault()}>
        {state !== "unloaded" ? <h1>{state}</h1> : null}
        <textarea
          className={style.textarea}
          value={config}
          onChange={(e) => {
            // @ts-expect-error
            const value = e.target!.value;
            if (!value) {
              alert("No value");
              return;
            }
            setConfig(value);
          }}
        />
        <button className={style.buttonPrimary} onClick={() => update()}>
          Send
        </button>
      </form>
      <SysControl />
      <AppControl />
    </>
  );
};

const SysControl = () => {
  const { reboot, shutdown } = useSysCalls();
  return (
    <div>
      <button onClick={reboot}>Reboot</button>
      <button onClick={shutdown}>Shutdown</button>
    </div>
  );
};

const AppControl = () => {
  const { pullRestart, restart } = useAppCalls();
  return (
    <div>
      <button onClick={restart}>Pull & Restart</button>
      <button onClick={pullRestart}>Restart</button>
    </div>
  );
};
