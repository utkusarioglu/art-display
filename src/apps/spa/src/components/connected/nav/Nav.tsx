import { Link, useLocation } from "wouter-preact";
import style from "./nav.module.css";
import type { FC, PropsWithChildren } from "preact/compat";

const LINKS = [
  {
    title: "Display",
    href: "/",
  },
  {
    title: "Details",
    href: "/details/1",
  },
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

export const Nav: FC<PropsWithChildren> = ({ children }) => {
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
        {children}
      </ul>
    </nav>
  );
};
