// import type { ArtworkDetails } from "../source.types.mts";

// const ART_TYPES = [
//   "photograph",
//   "painting",
//   "digital_art",
//   "sculpture",
//   "drawing",
//   "miniature",
// ];

// const API_KEYS = import.meta.env.VITE_ART_SEARCH_API_KEYS_CSV.split(",");

// export async function artSearch(): Promise<ArtworkDetails> {
//   const params = {
//     type: ART_TYPES[Math.floor(ART_TYPES.length * Math.random())],
//     offset: "" + Math.round(Math.random() * 1000),
//   };
//   const url = new URL("https://api.artsearch.io/artworks");
//   url.searchParams.append("type", params.type);
//   url.searchParams.append("offset", params.offset);
//   url.searchParams.append("number", "1");
//   console.log(API_KEYS);

//   const response = await fetch(url, {
//     method: "GET",
//     headers: {
//       "x-api-key": API_KEYS[0], // TODO shall rotate api keys
//     },
//   })
//     .then((response) => {
//       if (!response.ok)
//         throw new Error(`HTTP error! Status: ${response.status}`);
//       return response.json();
//     })
//     .catch((error) => {
//       console.error("Fetch error", error);
//     });

//   // try {
//   const artwork = response.artworks[0];

//   const infoUrl = new URL("https://google.com/search");
//   infoUrl.searchParams.set("q", artwork.title);

//   return {
//     request: {
//       params,
//       url,
//       response,
//     },
//     detailsUrl: infoUrl.toString(),
//     // infoUrl: undefined,
//     title: artwork.title,
//     artist: artwork.author,
//     origin: artwork.origin,
//     description: artwork.description,
//     dates: {
//       start: artwork.start_date,
//       end: artwork.end_date,
//     },
//     url: artwork.image,
//   };
//   // } catch (e) {
//   //   throw new Error("failed");
//   //   // console.log(e, { params, url, response });
//   // }
// }
