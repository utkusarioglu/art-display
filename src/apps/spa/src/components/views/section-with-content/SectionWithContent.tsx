import type { FC, ReactNode } from "preact/compat";
import s from "./section-with-content.module.css";

interface SectionWithContentProps {
  Title: ReactNode;
  Content: ReactNode;
}

export const SectionWithContent: FC<SectionWithContentProps> = ({
  Title,
  Content,
}) => {
  return (
    <section className={s.section}>
      <h3 className={s.sectionTitle}>{Title}</h3>
      {Content}
    </section>
  );
};
