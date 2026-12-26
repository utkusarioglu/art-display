import { Link } from "wouter-preact";
import { useSqlExamples } from "../../../hooks/sql/sql.mts";
import style from "./sql-examples.module.css";

export const SqlExamples = () => {
  const { data, isLoading, error } = useSqlExamples();
  if (isLoading) {
    return <span>loading</span>;
  }

  if (error) {
    return <div>error: {error}</div>;
  }

  return (
    <div className={style.container}>
      {data!.map(({ title, href }) => (
        <Link className={style.link} href={href}>
          <h3 className={style.heading}>{title}</h3>
          <code className={style.href}>{href}</code>
        </Link>
      ))}
    </div>
  );
};
