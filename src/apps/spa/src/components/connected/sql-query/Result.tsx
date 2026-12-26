import { useSqlQuery } from "../../../hooks/sql/sql.mts";
import { Json } from "../../views/json/Json";
import style from "./result.module.css";

export const SqlQueryResult = () => {
  const { data, isLoading, error } = useSqlQuery();
  if (isLoading) {
    return <span>loading</span>;
  }

  if (error) {
    return <div>error: {error}</div>;
  }

  return (
    <div>
      <pre className={style.pre}>
        <code>
          <Json code={JSON.stringify(data, null, 2)} />
        </code>
      </pre>
    </div>
  );
};
