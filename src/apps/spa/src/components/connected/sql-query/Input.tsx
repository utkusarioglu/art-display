import { useSqlQueryInput } from "../../../hooks/sql/sql-query-input.mts";
import style from "./input.module.css";

export const SqlQueryInput = () => {
  const { args, setArgs, disabled } = useSqlQueryInput();

  return (
    <form className={style.form} onSubmit={(e) => e.preventDefault()}>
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
