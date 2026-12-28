import { Link, useLocation } from "wouter-preact";
import style from "./nav.module.css";

const LINKS = [
  {
    title: "Stats",
    href: "/stats",
  },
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
