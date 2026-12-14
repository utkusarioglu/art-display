// import type { ArtworkDetails } from "../source.types.mts";

// export function placehold(): Promise<ArtworkDetails> {
//   const resolution = "1920x1080";
//   const url = `https://placehold.co/${resolution}`;

//   const infoUrl = new URL("https://google.com/search");
//   infoUrl.searchParams.set(
//     "q",
//     "what is the best way to tell a goat that I'm not a good bunny but I could in fact cosplay as a wool covered sparrow",
//   );

//   return new Promise<ArtworkDetails>((resolve) => {
//     setTimeout(() => {
//       return resolve({
//         url,
//         artist: "Placehold",
//         title: resolution,
//         origin: "somewhere",
//         description: "none",
//         detailsUrl: infoUrl.toString(),
//         dates: {
//           start: 1900,
//           end: 1901,
//         },
//         request: {
//           params: undefined,
//           url: new URL(url),
//           response: {} as Response,
//         },
//       });
//     }, 1000);
//   });
// }
