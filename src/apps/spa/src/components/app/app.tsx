import { MainUi } from "../main-ui/MainUi";
import style from "./app.module.css";

export const App = () => {
  return (
    <>
      <MainUi />
      <div className={style.hideCursor}></div>
    </>
  );
};
