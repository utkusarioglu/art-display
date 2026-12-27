import { useSqlQueryInput } from "../../../hooks/sql/sql-query-input.mts";
import style from "./input.module.css";

export const SqlQueryInput = () => {
  const { name, setName, args, setArgs, refresh, disabled } =
    useSqlQueryInput();

  return (
    <form className={style.form} onSubmit={(e) => e.preventDefault()}>
      <div className={style.nameContainer}>
        <input
          disabled={disabled}
          value={name}
          onChange={(e) =>
            // @ts-expect-error
            setName(e.target!.value)
          }
          className={[style.input, style.name].join(" ")}
        />
        <button
          disabled={disabled}
          className={style.refresh}
          onClick={() => refresh()}
        >
          Refresh Declaration
        </button>
      </div>
      <textarea
        disabled={disabled}
        value={args}
        onChange={(e) =>
          // @ts-expect-error
          setArgs(e.target!.value)
        }
        className={[style.input, style.args].join(" ")}
      />
    </form>
  );
};
