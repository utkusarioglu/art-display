type ColorNames = "orange" | "blue" | "green" | "red" | "gray";
type ColorTones = "0" | "1" | "2" | "3" | "4" | "5";

type SpecialColors = "transparent";

export type ColorCodes = `${ColorNames}-${ColorTones}` | SpecialColors;
