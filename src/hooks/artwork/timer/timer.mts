import type { TimerConstructorParams } from "./timer.types.mts";

export class Timer {
  private warnId: number | undefined;
  private actId: number | undefined;
  private params: TimerConstructorParams;

  constructor(p: TimerConstructorParams) {
    this.params = p;
  }

  private scheduleWarn(): Promise<void> {
    if (this.warnId) {
      clearTimeout(this.warnId);
    }
    return new Promise<void>((resolve) => {
      const dur = this.params.act.duration - this.params.warn.duration;
      this.warnId = window.setTimeout(() => {
        this.runWarn();
        resolve();
      }, dur);
    });
  }

  private runWarn() {
    return this.params.warn.callback();
  }

  private scheduleAct(): Promise<void> {
    if (this.actId) {
      clearTimeout(this.actId);
    }
    return new Promise<void>((resolve, reject) => {
      this.actId = window.setTimeout(() => {
        this.runAct().then(resolve).catch(reject);
      }, this.params.warn.duration);
    });
  }

  private async runAct() {
    try {
      return this.params.act.callback();
    } catch (e) {
      console.log("scheduleAct err", e);
    }
  }

  private async scheduleUnit() {
    try {
      await this.scheduleWarn();
      await this.scheduleAct();
    } catch (e) {}
  }

  async start() {
    console.log("starting with", this.params);
    await this.runAct();
    while (true) {
      await this.scheduleUnit();
    }
  }

  stop() {
    clearTimeout(this.actId);
    clearTimeout(this.warnId);
  }
}
