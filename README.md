<p align="center"><a href="https://tikiapi.com/models/nano-banana-3"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp"><img src="assets/banner-light.webp" alt="Nano Banana 3 API on TikiAPI: Pictures up to 8K" width="100%"></picture></a></p>

<h1 align="center">Nano Banana 3 API</h1>

<p align="center"><b>Nano Banana 3 costs $0.018 for a 1K image on TikiAPI: 1,000 images are $18. Google's own price is $33.60.</b><br>Working examples in Python and Node.js: a picture from text, your product placed into another photo, and one idea in four shapes at once.</p>

<p align="center">
<a href="https://tikiapi.com/dashboard/keys"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-key-dark.webp"><img src="assets/button-key-light.webp" alt="Get an API key" width="188"></picture></a>
<a href="https://tikiapi.com/docs"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-docs-dark.webp"><img src="assets/button-docs-light.webp" alt="Read the docs" width="188"></picture></a>
<a href="https://tikiapi.com/create"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/button-create-dark.webp"><img src="assets/button-create-light.webp" alt="Try it in the browser" width="188"></picture></a>
</p>

## Made with Nano Banana 3

<img src="assets/gallery.webp" alt="Six pictures made with Nano Banana 3: a golden Tiki on a surfboard, a magazine cover, a bay with wooden villas, a bottle of cold brew, a tropical breakfast and a travel poster" width="100%">

## Price

| | 1,000 images | Price at Google | You save | Rate |
| --- | --- | --- | --- | --- |
| **1K** | **$18** | $33.60 | 46% | $0.018 / image |
| **2K** | **$27** | $50.40 | 46% | $0.027 / image |
| **4K** | **$40** | $113 | 65% | $0.04 / image |
| **8K** | **$80** | $340.20 | 76% | $0.08 / image |

Google's price: [Google Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing), checked Dec 9, 2026.

<p align="center"><a href="https://tikiapi.com/models/nano-banana-3"><img src="https://tikiapi.com/card/nano-banana-3.png" alt="Nano Banana 3 price on TikiAPI right now" width="560"></a><br><sub>This card is drawn from the live catalog: it always shows today's price.</sub></p>

No subscription, and the balance never expires. $5 unlocks every model.

## Quick start

**1. Get a key.** [Create an account](https://tikiapi.com/login) and [make a key](https://tikiapi.com/dashboard/keys). A test key (`tk_test_…`) is free and returns sample results, so you can build everything before you spend anything.

**2. Run an example.**

```bash
git clone https://github.com/tikiapi/nano-banana-3-api
cd nano-banana-3-api
export TIKIAPI_KEY=tk_live_...

# Python 3.9 or newer
pip install -r requirements.txt
python examples/python/text_to_image.py

# or Node.js 18 or newer, nothing to install
node examples/node/text_to_image.mjs
```

Each example asks for the exact price first, places the order, waits for it and saves the file next to you.

<details>
<summary><b>One request with plain cURL</b></summary>

```bash
curl https://api.tikiapi.com/v1/generations \
  -H "Authorization: Bearer $TIKIAPI_KEY" \
  -H "Content-Type: application/json" \
  -H "Prefer: wait=60" \
  -d '{
    "model": "nano-banana-3",
    "prompt": "A golden tiki statue in sunglasses on a glossy magazine cover, the headline reads NANO BANANA 3, studio light",
    "aspect_ratio": "4:5",
    "resolution": "1K"
  }'
```

</details>

## Examples

| Example | Code | One run |
| --- | --- | --- |
| **Text to image**<br>A poster with a headline | [Python](examples/python/text_to_image.py) · [Node.js](examples/node/text_to_image.mjs) | $0.018 |
| **Edit with references**<br>Your product placed into another photo | [Python](examples/python/edit_photo.py) · [Node.js](examples/node/edit_photo.mjs) | $0.018 |
| **Batch**<br>One idea in four shapes, one call | [Python](examples/python/batch.py) · [Node.js](examples/node/batch.mjs) | $0.072 |
| **Webhook**<br>A signed call to your server when an order is ready | [Python](examples/python/webhook.py) · [Node.js](examples/node/webhook.mjs) | Free |
| **Client**<br>Price, order, wait, save: one small file to copy into your project | [Python](examples/python/tikiapi.py) · [Node.js](examples/node/tikiapi.mjs) | |

**Edit with references**

> Place the bottle from the first image on the counter of the beach bar from the second image. Keep the label and its text exactly as they are. Close shot, warm light from the string lights, the sea out of focus behind, an ad photo

<table><tr><td align="center"><img src="assets/inputs/bottle.jpg" alt="Input image 1" width="260"><br><sub>First image</sub></td><td align="center"><img src="assets/inputs/beach-bar-night.jpg" alt="Input image 2" width="260"><br><sub>Second image</sub></td><td align="center"><img src="assets/nb-edit.webp" alt="The result" width="300"><br><sub>What came back</sub></td></tr></table>

## What you can send

| Field | Type | Required | Value |
| --- | --- | --- | --- |
| `model` | string | Yes | nano-banana-3 |
| `prompt` | string | Yes | What the picture shows. Up to 4,000 characters. |
| `resolution` | string | No | 1K, 2K, 4K, 8K |
| `aspect_ratio` | string | No | One of 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, 1:4, 4:1, 1:8, 8:1. Without it the picture is square. |
| `images` | string[] | No | Up to 14 reference images as public https links (PNG, JPEG or WebP, up to 20 MB). |

**Sizes:** 1K, 2K, 4K and 8K · **Aspect ratios:** 1:1, 2:3, 3:2, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9, 1:4, 4:1, 1:8, 8:1 · **Reference images:** Up to 14 · **Result files:** Kept for 30 days

Model id: `nano-banana-3`. `POST /v1/generations/estimate` takes the same fields and answers with the price, without placing the order. The whole API is in the [OpenAPI file](https://tikiapi.com/openapi.json).

## Use it from Claude Code, Codex or Cursor

Connect the MCP server once and ask in plain words. You sign in in the browser, so there is no key to copy.

```bash
# Claude Code: then run /mcp and sign in
claude mcp add --transport http tikiapi https://mcp.tikiapi.com/mcp

# Codex
codex mcp add tikiapi --url https://mcp.tikiapi.com/mcp
codex mcp login tikiapi
```

Cursor: add this to `~/.cursor/mcp.json`.

```json
{ "mcpServers": { "tikiapi": { "url": "https://mcp.tikiapi.com/mcp" } } }
```

Then ask:

> Put this bottle on this beach bar with Nano Banana 3, 2K, 16:9. Show me the price first.

## Errors worth handling

Every error has the same shape: `{ "error": { "code", "message", "retryable", "request_id" } }`. Branch on `code`.

| Code | What to do |
| --- | --- |
| `insufficient_balance` | The balance doesn't cover the order. `top_up_url` in the error leads to the top-up page |
| `rate_limited`, `too_many_concurrent_jobs` | Wait for the seconds in `Retry-After`, or send `queue: true` to let the order wait its turn |
| `invalid_parameter` | `path` names the field and `hint` says what is expected |
| `content_refused`, `input_refused` | The model refused the prompt or a file. Change it before you send it again |
| `bad_input_file` | The link must be public and lead straight to the file |
| `provider_busy`, `timed_out` | Send the order again in a few minutes |

[All error codes](https://tikiapi.com/docs/errors)

## Questions

**Is Nano Banana 3 cheaper on TikiAPI than at Google?**<br>
Yes. 1,000 images, 1K: $18 on TikiAPI, $33.60 at Google's published price. That is 46% less.

**What sizes does Nano Banana 3 make?**<br>
1K, 2K, 4K and 8K. You pick the size in the request and pay the price of that size.

**Can I use my own images?**<br>
Yes. Pass public https links to your images (PNG, JPEG or WebP, up to 20 MB) in the images field to edit them or to guide style and content.

## The same key works for

<p align="center">
<a href="https://github.com/tikiapi/seedance-2.6-api"><img src="assets/more/seedance-2.6-api.webp" alt="Seedance 2.6 API" width="132"></a>
<a href="https://github.com/tikiapi/wan-3.0-api"><img src="assets/more/wan-3.0-api.webp" alt="Wan 3.0 API" width="132"></a>
<a href="https://github.com/tikiapi/kling-4.5-api"><img src="assets/more/kling-4.5-api.webp" alt="Kling 4.5 API" width="132"></a>
<a href="https://github.com/tikiapi/gemini-omni-api"><img src="assets/more/gemini-omni-api.webp" alt="Gemini Omni 1.2 Flash API" width="132"></a>
<a href="https://github.com/tikiapi/magi-2-api"><img src="assets/more/magi-2-api.webp" alt="MAGI-2 API" width="132"></a>
<a href="https://github.com/tikiapi/happywan-api"><img src="assets/more/happywan-api.webp" alt="HappyWan API" width="132"></a>
<a href="https://github.com/tikiapi/muse-api"><img src="assets/more/muse-api.webp" alt="Muse Video 2 and Muse Image 2 API" width="132"></a>
<a href="https://github.com/tikiapi/gpt-image-api"><img src="assets/more/gpt-image-api.webp" alt="GPT Image 2.6 API" width="132"></a>
<a href="https://github.com/tikiapi/seedream-api"><img src="assets/more/seedream-api.webp" alt="Seedream 5.5 and 5.0 API" width="132"></a>
<a href="https://github.com/tikiapi/suno-api"><img src="assets/more/suno-api.webp" alt="Suno V6 API" width="132"></a>
<a href="https://github.com/tikiapi/audio-api"><img src="assets/more/audio-api.webp" alt="Fish Audio, ElevenLabs and Whisper API" width="132"></a>
<a href="https://github.com/tikiapi/llm-api"><img src="assets/more/llm-api.webp" alt="Claude, GPT, Gemini, Kimi, GLM and Grok API" width="132"></a>
</p>

[All models and prices](https://tikiapi.com/models) · [Docs](https://tikiapi.com/docs) · [Skills for AI agents](https://github.com/tikiapi/skills) · [Status](https://status.tikiapi.com) · [support@tikiapi.com](mailto:support@tikiapi.com)

<sub>The code is under the [MIT licence](LICENSE). Nano Banana 3 is made by Google; the name belongs to its owner. TikiAPI is an independent service, not affiliated with Google. The golden Tiki was drawn with Nano Banana 3 on TikiAPI.</sub>
