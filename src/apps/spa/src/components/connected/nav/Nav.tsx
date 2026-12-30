import { Link, useLocation } from "wouter-preact";
import style from "./nav.module.css";

const LINKS = [
  {
    title: "App",
    href: "/app",
  },
  {
    title: "Config",
    href: "/app/config",
  },
  {
    title: "Log",
    href: "/app/log",
  },
  {
    title: "Stats",
    href: "/stats",
  },
  {
    title: "SQL",
    href: "/sql",
  },
];

export const Nav = () => {
  const [location] = useLocation();
  return (
    <nav>
      <ul className={style.ul}>
        {LINKS.map(({ title, href }) => (
          <li>
            <Link
              className={[
                style.link,
                location === href ? style.active : undefined,
              ]
                .filter((v) => v !== undefined)
                .join(" ")}
              href={href}
            >
              {title}
            </Link>
          </li>
        ))}
      </ul>
    </nav>
  );
};
