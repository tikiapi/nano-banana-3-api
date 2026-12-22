// Text to image: a poster with a headline.

import { make } from "./tikiapi.mjs";

await make("text_to_image", {
  model: "nano-banana-3",
  prompt: "A vintage travel poster of a tropical bay seen from a hotel balcony, the headline reads SLOW DOWN, flat colours, soft paper texture",
  aspect_ratio: "4:5",
  resolution: "1K",
});
