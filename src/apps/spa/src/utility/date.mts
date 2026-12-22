export function makeDateString(start?: number, end?: number) {
  return [start, end && end !== start && end].filter((v) => !!v).join("-");
}
