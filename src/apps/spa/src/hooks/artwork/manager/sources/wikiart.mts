// import type { ArtworkDetails } from "../source.types.mts";

// async function startSession() {
//   const sessionUrl = new URL("https://www.wikiart.org/en/Api/2/login");
//   sessionUrl.searchParams.append("accessCode", "7723b7cb53744442");
//   sessionUrl.searchParams.append("secretCode", "9044c5a8e5bce55b");
//   const response = await fetch(sessionUrl, {
//     headers: {
//       "Content-Type": "application/json",
//     },
//   })
//     .then((response) => {
//       if (!response.ok) {
//         throw new Error(`HTTP error! Status: ${response.status}`);
//       }
//       return response.json();
//     })
//     .catch((error) => {
//       console.error("Fetch error", error);
//     });
//   return response;
// }

// async function getArtists() {
//   const artistUrl = new URL("https://www.wikiart.org/en/api/2/UpdatedArtists");
//   artistUrl.searchParams.append("fromDate", "0");

//   return await fetch(artistUrl, {
//     headers: {
//       "Content-Type": "application/json",
//     },
//   })
//     .then((response) => {
//       if (!response.ok) {
//         throw new Error(`HTTP error! Status: ${response.status}`);
//       }
//       return response.json();
//     })
//     .catch((error) => {
//       console.error("Fetch error", error);
//     });
// }

// async function getArtworks(artistId: string) {
//   const artworkUrl = new URL(
//     "https://www.wikiart.org/en/api/2/PaintingsByArtist",
//   );

//   artworkUrl.searchParams.append("id", artistId);
//   artworkUrl.searchParams.append("imageFormat", "HD");

//   const response = await fetch(artworkUrl, {
//     headers: {
//       "Content-Type": "application/json",
//     },
//   })
//     .then((response) => {
//       if (!response.ok) {
//         throw new Error(`HTTP error! Status: ${response.status}`);
//       }
//       return response.json();
//     })
//     .catch((error) => {
//       console.error("Fetch error", error);
//     });

//   return { response, artworkUrl };
// }

// const TEMP_ID = "57726d7aedc2cb3880b478b9";

// export async function wikiart(): Promise<ArtworkDetails> {
//   const session = await startSession();
//   console.log("s", session);
//   // const artists = await getArtists();

//   // console.log("artists", artists);

//   // const { response: artworks, artworkUrl } = await getArtworks(TEMP_ID);
//   // console.log("artworks", artworks);

//   const artworks = [];
//   const index = Math.floor(artworks.length * Math.random());
//   const artwork = artworks[index];

//   return {
//     request: {
//       params: undefined,
//       url: artworkUrl,
//       response: artworks,
//     },
//     title: undefined,
//     artist: artwork.author,
//     origin: undefined,
//     description: undefined,
//     infoUrl: artwork.url,
//     dates: undefined,
//     url: artwork.download_url,
//   };
// }
