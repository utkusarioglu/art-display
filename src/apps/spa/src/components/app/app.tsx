import { Route, Switch } from "wouter-preact";
import { ArtworkRoute } from "../routes/artwork/Artwork";
import { DetailsRoute } from "../routes/details/Details";

export const App = () => {
  return (
    <>
      <Switch>
        <Route path="/">
          <ArtworkRoute />
        </Route>
        <Route path="/details/:id">
          <DetailsRoute />
        </Route>
      </Switch>
    </>
  );
};
