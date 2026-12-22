import { Link } from "wouter-preact";
import style from "./404.module.css";

export const Route404 = () => {
  return (
    <div className={style.page}>
      <div className={style.container}>
        <h1 className={style.heading}>404</h1>
        <Link className={style.link} href="/">
          Go Home
        </Link>
      </div>
    </div>
  );
};
