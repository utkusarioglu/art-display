import { Link } from "wouter-preact";
import style from "./nav.module.css";

const LINKS = [
  // {
  //   title: "App",
  //   href: "/app",
  // },
  {
    title: "Config",
    href: "/app/config",
  },
  {
    title: "SQL",
    href: "/sql",
  },
];

export const Nav = () => {
  return (
    <nav>
      <ul className={style.ul}>
        {LINKS.map(({ title, href }) => (
          <li>
            <Link className={style.link} href={href}>
              {title}
            </Link>
          </li>
        ))}
      </ul>
    </nav>
  );
};
