import { useLocation } from "wouter-preact";
import s from "./details-nav.module.css";
import { ButtonLink } from "../../elems/button-link/ButtonLink";

function useDetailsLocation() {
  const [nav, to] = useLocation();

  const splat = nav.split("/").slice(0, -1);
  console.log();
  console.log([...splat, parseInt(nav.at(-1)!) - 1]);

  const next = () => {
    to([...splat, parseInt(nav.at(-1)!) + 1].join("/"));
  };
  const prev = () => {
    to([...splat, parseInt(nav.at(-1)!) - 1].join("/"));
  };

  return {
    next,
    prev,
  };
}

export const DetailsNav = () => {
  const { prev, next } = useDetailsLocation();
  return (
    <>
      <li>
        <ButtonLink
          onClick={prev}
          color="green-1"
          padding="small"
          textAlign="center"
          className={s.button}
        >
          Prev
        </ButtonLink>
      </li>
      <li>
        <ButtonLink
          onClick={next}
          color="blue-1"
          padding="small"
          textAlign="center"
          className={s.button}
        >
          Next
        </ButtonLink>
      </li>
    </>
  );
};
