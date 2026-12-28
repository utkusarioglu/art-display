import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";
import { Route404 } from "../routes/404/404";
import { AppConfigRoute } from "../routes/app/config/Config";
import { SqlExamplesRoute } from "../routes/sql-examples/SqlExamples.route";
import { SWRConfig } from "swr";
import { SERVER_URL } from "../../constants.mts";
import { SqlQueryRoute } from "../routes/sql-query/SqlQuery.route";
// import { StatsRoute } from "../routes/stats/Stats.route";
import { lazy, Suspense } from "preact/compat";
import { Frame } from "../views/frame/Frame";

const StatsRoute = lazy(() =>
  import("../routes/stats/Stats.route").then((v) => v.StatsRoute),
);

const fetcher = (path: string) => {
  const url = new URL(path, SERVER_URL);

  return fetch(url).then((res) => {
    if (!res.ok) throw new Error("Request failed");
    return res.json();
  });
};

export const App = () => {
  return (
    <SWRConfig value={{ fetcher }}>
      <Suspense fallback={<Frame type="loading" />}>
        <Switch>
          <Route path="/" component={ArtworkRoute} />
          <Route path="/details/:imageId?" component={DetailsRoute} />
          <Route path="/app/config" component={AppConfigRoute} />
          <Route path="/sql" component={SqlExamplesRoute} />
          <Route path="/sql/query" component={SqlQueryRoute} />
          <Route path="/stats" component={StatsRoute} />
          <Route component={Route404} />
        </Switch>
      </Suspense>
    </SWRConfig>
  );
};
