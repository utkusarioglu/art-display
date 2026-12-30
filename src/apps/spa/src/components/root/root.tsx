import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { Route404 } from "../routes/404/404";
import { SWRConfig } from "swr";
import { Suspense } from "preact/compat";
import { Frame } from "../views/frame/Frame";
import { fetcher } from "./fetcher.mts";
import {
  DetailsRouteLazy,
  AppConfigRouteLazy,
  SqlExamplesRouteLazy,
  SqlQueryRouteLazy,
  StatsRouteLazy,
  AppRouteLazy,
} from "./lazy.mts";
import { AppLogRoute } from "../routes/app/log/Log.route";

export const Root = () => {
  return (
    <SWRConfig value={{ fetcher }}>
      <Suspense fallback={<Frame type="loading" />}>
        <Switch>
          <Route path="/" component={ArtworkRoute} />
          <Route path="/details/:imageId?" component={DetailsRouteLazy} />
          <Route path="/app" component={AppRouteLazy} />
          <Route path="/app/config" component={AppConfigRouteLazy} />
          <Route path="/app/log" component={AppLogRoute} />
          <Route path="/sql" component={SqlExamplesRouteLazy} />
          <Route path="/sql/query" component={SqlQueryRouteLazy} />
          <Route path="/stats" component={StatsRouteLazy} />
          <Route component={Route404} />
        </Switch>
      </Suspense>
    </SWRConfig>
  );
};
