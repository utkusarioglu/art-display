import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";
import { Route404 } from "../routes/404/404";
import { AppConfigRoute } from "../routes/app/config/Config";

export const App = () => {
  return (
    <Switch>
      <Route path="/" component={ArtworkRoute} />
      <Route path="/details/:imageId?" component={DetailsRoute} />
      <Route path="/app/config" component={AppConfigRoute} />
      <Route component={Route404} />
    </Switch>
  );
};
