import { useStats } from "../../../hooks/stats/stats.hook.mts";
import { Json } from "../../views/json/Json";

export const Stats = () => {
  const { data, isLoading, error } = useStats();

  if (error) {
    return <div>{error.stack || error.toString()}</div>;
  }

  if (isLoading) {
    return <div>Loading</div>;
  }

  return (
    <pre>
      <Json code={JSON.stringify(data, null, 2)} />
    </pre>
  );
};
