import type { ArtworkDetails } from "../../../hooks/details/details.hook.types.mts";
import { useInteract } from "../../../hooks/interact/interact.mts";
import { Button } from "../../elems/button/Button";
import { type FC } from "preact/compat";
import style from "./interact.module.css";

interface InteractProps {
  artwork: ArtworkDetails;
}

export const Interact: FC<InteractProps> = ({ artwork }) => {
  const interact = useInteract(artwork);

  return (
    <div className={style.container}>
      <Button color="orange-1" padding="small" onClick={interact.vibe}>
        Vibe
      </Button>
      <Button padding="small" color="green-1" onClick={interact.like}>
        Like
      </Button>
      <Button padding="small" color="red-1" onClick={interact.dislike}>
        Dislike
      </Button>
      <Button padding="small" color="blue-1" onClick={interact.download}>
        Download ▼
      </Button>
    </div>
  );
};
