import { useAppConfig } from "../../../hooks/app-config/config.hook.mts";
import style from "./config.module.css";
import { SysControl, AppControl } from "./AppControls";

export const AppConfig = () => {
  const { state, config, submitConfig, updateConfig } = useAppConfig();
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
            updateConfig(value);
          }}
        />
        <button className={style.buttonPrimary} onClick={() => submitConfig()}>
          Send
        </button>
      </form>
      <SysControl />
      <AppControl />
    </>
  );
};
