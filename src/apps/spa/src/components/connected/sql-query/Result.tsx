import { useSqlQuery } from "../../../hooks/sql/sql.mts";
import { Json } from "../../views/json/Json";
import style from "./result.module.css";

function parseCode(data: any): string {
  try {
    return JSON.stringify(data, null, 2);
  } catch (e) {
    console.log(e);
    return "ILLEGAL";
  }
}

export const SqlQueryResult = () => {
  const { data, isLoading, error } = useSqlQuery();
  if (isLoading) {
    return <span className={style.center}>Loading…</span>;
  }

  if (error) {
    return (
      <div className={style.center}>
        <pre>{error.stack ? error.stack : error.toString()}</pre>
      </div>
    );
  }

  return (
    <div>
      <pre className={style.pre}>
        <code>
          <Json code={parseCode(data)} />
        </code>
      </pre>
    </div>
  );
};
