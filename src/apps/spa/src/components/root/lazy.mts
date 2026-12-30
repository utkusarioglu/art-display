import { lazy } from "preact/compat";

export const DetailsRouteLazy = lazy(() =>
  import("../routes/details/Details.route").then((v) => v.DetailsRoute),
);
export const AppConfigRouteLazy = lazy(() =>
  import("../routes/app/config/Config.route").then((v) => v.AppConfigRoute),
);
export const SqlExamplesRouteLazy = lazy(() =>
  import("../routes/sql-examples/SqlExamples.route").then(
    (v) => v.SqlExamplesRoute,
  ),
);
export const SqlQueryRouteLazy = lazy(() =>
  import("../routes/sql-query/SqlQuery.route").then((v) => v.SqlQueryRoute),
);
export const StatsRouteLazy = lazy(() =>
  import("../routes/stats/Stats.route").then((v) => v.StatsRoute),
);

export const AppRouteLazy = lazy(() =>
  import("../routes/app/App.route").then((v) => v.AppRoute),
);

export const LogRouteLazy = lazy(() =>
  import("../routes/app/log/Log.route").then((v) => v.AppLogRoute),
);
