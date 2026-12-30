import type { FC, ReactNode } from "preact/compat";
import s from "./section-with-md-content.module.css";
import Markdown from "markdown-to-jsx";
import { SectionWithContent } from "../section-with-content/SectionWithContent";

interface SectionWithMdContentProps {
  Title: ReactNode;
  content: string;
}

export const SectionWithMdContent: FC<SectionWithMdContentProps> = ({
  Title,
  content,
}) => (
  <SectionWithContent
    Title={Title}
    Content={
      <Markdown
        options={{
          overrides: {
            a: {
              props: {
                className: s.mdLink,
                target: "_blank",
                rel: "noopener noreferrer",
              },
            },
          },
        }}
      >
        {content}
      </Markdown>
    }
  />
);
