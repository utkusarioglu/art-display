export interface TimerConstructorParams {
  act: {
    duration: number;
    callback: () => Promise<void>;
  };
  warn: {
    duration: number;
    callback: () => void;
  };
}
