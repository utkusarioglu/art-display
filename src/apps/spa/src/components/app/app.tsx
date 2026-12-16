import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";

export const App = () => {
  return (
    <Switch>
      <Route path="/" component={ArtworkRoute} />
      <Route path="/details/:imageId?" component={DetailsRoute} />
    </Switch>
  );
};
