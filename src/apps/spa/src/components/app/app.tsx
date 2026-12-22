import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";
// import { Route404 } from "../routes/404/404";

export const App = () => {
  return (
    <Switch>
      <Route path="/" component={ArtworkRoute} />
      <Route path="/details/:imageId?" component={DetailsRoute} />
      {/* <Route component={Route404} /> */}
    </Switch>
  );
};
