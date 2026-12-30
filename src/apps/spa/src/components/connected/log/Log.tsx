import { useAppLog } from "../../../hooks/log/log.hook.mts";
import { Button } from "../../elems/button/Button";
import { Row } from "../../elems/row/Row";
import { Json } from "../../views/json/Json";
import s from "./log.module.css";

export const Log = () => {
  const { data, isLoading, error } = useAppLog();

  if (error) {
    return <div>error: {error.stack || error.toString()}</div>;
  }

  if (isLoading) {
    return "Loading...";
  }

  if (!data) {
    return "Empty data";
  }

  return (
    <>
      <Row color="gray-0">
        <Button color="red-1" padding="none">
          Delete (TODO)
        </Button>
      </Row>
      <pre className={s.pre}>
        {data
          .split("\n")
          .filter((v) => v.length)
          .reverse()
          .map((line, i) => (
            <div className={s.line} key={i}>
              <Json code={formatJson(line)} />
            </div>
          ))}
      </pre>
    </>
  );
};

function formatJson(s: string): string {
  try {
    return JSON.stringify(JSON.parse(s), null, 2);
  } catch (e) {
    return s;
  }
}
