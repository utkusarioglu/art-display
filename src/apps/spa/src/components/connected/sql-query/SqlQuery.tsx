import { SqlQueryInput } from "./Input";
import { SqlQueryResult } from "./Result";
import { SqlNameTree } from "./tree/SqlNameTree";
import s from "./query.module.css";
import cn from "classnames";

export const SqlQuery = () => {
  return (
    <div className={cn(s.container)}>
      <div>
        <SqlQueryInput />
        <SqlNameTree />
      </div>
      <SqlQueryResult />
    </div>
  );
};
