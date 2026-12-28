import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";
import { Route404 } from "../routes/404/404";
import { AppConfigRoute } from "../routes/app/config/Config";
import { SqlExamplesRoute } from "../routes/sql-examples/SqlExamples.route";
import { SWRConfig } from "swr";
import { SERVER_URL } from "../../constants.mts";
import { SqlQueryRoute } from "../routes/sql-query/SqlQuery.route";
import { StatsRoute } from "../routes/stats/Stats.route";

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
      <Switch>
        <Route path="/" component={ArtworkRoute} />
        <Route path="/details/:imageId?" component={DetailsRoute} />
        <Route path="/app/config" component={AppConfigRoute} />
        <Route path="/sql" component={SqlExamplesRoute} />
        <Route path="/sql/query" component={SqlQueryRoute} />
        <Route path="/stats" component={StatsRoute} />
        <Route component={Route404} />
      </Switch>
    </SWRConfig>
  );
};
