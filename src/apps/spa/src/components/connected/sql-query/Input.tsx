import { useSqlQueryInput } from "../../../hooks/sql/sql-query-input.mts";
import style from "./input.module.css";

export const SqlQueryInput = () => {
  const { name, setName, args, setArgs } = useSqlQueryInput();

  return (
    <form className={style.form}>
      <input
        value={name}
        onChange={(e) =>
          // @ts-expect-error
          setName(e.target!.value)
        }
        className={[style.input, style.name].join(" ")}
      />
      <textarea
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
