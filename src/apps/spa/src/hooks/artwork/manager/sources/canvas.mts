// import type { ArtworkDetails } from "../source.types.mts";

// interface BackgroundOptions {
//   width?: number;
//   height?: number;
//   scale?: number;

//   /** Number of gradients */
//   layers?: number;

//   /** Palette as HSL colors (hue, saturation, lightness) */
//   palette?: string[];

//   /** Contrast intensity (0–1) */
//   contrast?: number;

//   /** Overall color saturation multiplier */
//   saturation?: number;

//   /** Gradient opacity range */
//   opacity?: [number, number];

//   /** Gradient blending mode */
//   blend?: GlobalCompositeOperation;
// }

// export function generateRandomBackground({
//   width = 20,
//   height = 20,
//   scale = 2,
//   layers = 7,
//   palette = [
//     "hsl(220, 80%, 45%)",
//     "hsl(270, 75%, 55%)",
//     "hsl(190, 85%, 50%)",
//     "hsl(330, 70%, 55%)",
//   ],
//   contrast = 0.5,
//   saturation = 1,
//   opacity = [0.4, 0.9],
//   blend = "screen",
// }: BackgroundOptions = {}): string {
//   const w = width * scale;
//   const h = height * scale;

//   const canvas = document.createElement("canvas");
//   canvas.width = w;
//   canvas.height = h;

//   const ctx = canvas.getContext("2d")!;

//   const random = (min: number, max: number) =>
//     min + Math.random() * (max - min);

//   const pick = <T,>(items: T[]): T =>
//     items[Math.floor(Math.random() * items.length)];

//   // Extract HSL components from palette.
//   const colors = palette.map((value) => {
//     const match = value.match(
//       /hsl\(\s*([\d.]+)\s*,\s*([\d.]+)%\s*,\s*([\d.]+)%\s*\)/,
//     );

//     if (!match) throw new Error(`Invalid HSL color: ${value}`);

//     return {
//       h: Number(match[1]),
//       s: Number(match[2]) * saturation,
//       l: Number(match[3]),
//     };
//   });

//   const getColor = (alpha: number) => {
//     const c = pick(colors);
//     const lightness = 50 + (c.l - 50) * (1 + contrast);

//     return `hsla(${c.h}, ${Math.min(c.s, 100)}%, ${Math.max(0, Math.min(100, lightness))}%, ${alpha})`;
//   };

//   // Base background.
//   ctx.fillStyle = getColor(1);
//   ctx.fillRect(0, 0, w, h);

//   // Gradient layers.
//   for (let i = 0; i < layers; i++) {
//     const x = random(0, w);
//     const y = random(0, h);
//     const radius = random(w * 0.2, w * 0.8);

//     const alpha = random(...opacity);

//     let gradient: CanvasGradient;

//     switch (Math.floor(random(0, 3))) {
//       case 0: {
//         // Radial
//         gradient = ctx.createRadialGradient(x, y, 0, x, y, radius);
//         break;
//       }

//       case 1: {
//         // Linear
//         const angle = random(0, Math.PI * 2);

//         gradient = ctx.createLinearGradient(
//           x,
//           y,
//           x + Math.cos(angle) * radius,
//           y + Math.sin(angle) * radius,
//         );
//         break;
//       }

//       default: {
//         // Conic
//         gradient = ctx.createConicGradient(random(0, Math.PI * 2), x, y);
//       }
//     }

//     gradient.addColorStop(0, getColor(alpha));
//     gradient.addColorStop(1, "transparent");

//     ctx.globalCompositeOperation = blend;
//     ctx.fillStyle = gradient;
//     ctx.fillRect(0, 0, w, h);
//   }

//   ctx.globalCompositeOperation = "source-over";

//   // Subtle dithering to reduce gradient banding.
//   const image = ctx.getImageData(0, 0, w, h);
//   const data = image.data;

//   for (let i = 0; i < data.length; i += 4) {
//     const noise = random(-2, 2);

//     data[i] += noise;
//     data[i + 1] += noise;
//     data[i + 2] += noise;
//   }

//   ctx.putImageData(image, 0, 0);

//   // Downsample for antialiasing.
//   if (scale > 1) {
//     const output = document.createElement("canvas");
//     output.width = width;
//     output.height = height;

//     const outCtx = output.getContext("2d")!;
//     outCtx.imageSmoothingEnabled = true;
//     outCtx.imageSmoothingQuality = "high";
//     outCtx.drawImage(canvas, 0, 0, width, height);

//     return output.toDataURL("image/png");
//   }

//   return canvas.toDataURL("image/png");
// }

// // function generateRandomBackground(width: number, height: number): string {
// //   const canvas = document.createElement("canvas");
// //   canvas.width = width;
// //   canvas.height = height;

// //   const ctx = canvas.getContext("2d")!;

// //   const random = (min: number, max: number) =>
// //     min + Math.random() * (max - min);

// //   const color = () =>
// //     `hsl(${random(0, 360)}, ${random(50, 100)}%, ${random(35, 75)}%)`;

// //   // Base color
// //   ctx.fillStyle = color();
// //   ctx.fillRect(0, 0, width, height);

// //   // Random gradients
// //   const gradients = Math.floor(random(4, 9));

// //   for (let i = 0; i < gradients; i++) {
// //     const x = random(0, width);
// //     const y = random(0, height);
// //     const radius = random(width * 0.2, width * 0.8);

// //     let gradient: CanvasGradient;

// //     switch (Math.floor(random(0, 3))) {
// //       case 0: {
// //         // Radial gradient
// //         gradient = ctx.createRadialGradient(x, y, 0, x, y, radius);
// //         break;
// //       }

// //       case 1: {
// //         // Linear gradient
// //         const angle = random(0, Math.PI * 2);
// //         gradient = ctx.createLinearGradient(
// //           x,
// //           y,
// //           x + Math.cos(angle) * radius,
// //           y + Math.sin(angle) * radius,
// //         );
// //         break;
// //       }

// //       default: {
// //         // Conic gradient
// //         gradient = ctx.createConicGradient(random(0, Math.PI * 2), x, y);
// //       }
// //     }

// //     const c = color();

// //     gradient.addColorStop(
// //       0,
// //       `${c.replace("hsl", "hsla").replace(")", ", 0.8)")}`,
// //     );
// //     gradient.addColorStop(1, "transparent");

// //     ctx.globalCompositeOperation = "screen";
// //     ctx.fillStyle = gradient;
// //     ctx.fillRect(0, 0, width, height);
// //   }

// //   ctx.globalCompositeOperation = "source-over";

// //   return canvas.toDataURL("image/png");
// // }

// export function canvas(): Promise<ArtworkDetails> {
//   // const url = generateRandomBackground(
//   //   window.innerWidth * 2,
//   //   window.innerHeight * 2,
//   // );
//   const url = generateRandomBackground({
//     width: window.innerWidth * 4,
//     height: window.innerHeight * 4,
//     palette: [
//       "hsl(215, 70%, 35%)",
//       "hsl(245, 65%, 45%)",
//       "hsl(190, 65%, 40%)",
//       "hsl(270, 55%, 35%)",
//     ],
//     contrast: 0.8,
//     saturation: 0.8,
//     layers: 8,
//   });

//   return new Promise<ArtworkDetails>((resolve) => {
//     setTimeout(() => {
//       return resolve({
//         url,
//         artist: "Canvas",
//         title: undefined,
//         origin: undefined,
//         description: undefined,
//         detailsUrl: undefined,
//         dates: undefined,
//         request: {
//           params: undefined,
//           url: new URL(url),
//           response: {} as Response,
//         },
//       });
//     }, 500);
//   });
// }
