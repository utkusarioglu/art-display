export function makeDateString(start?: number, end?: number) {
  console.log(start, end);
  return [start, end && end !== start && end].filter((v) => !!v).join("-");
}
