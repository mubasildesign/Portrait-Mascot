# Portrait Mascot

Turn a face photo into an illustrated website mascot. Move your cursor and the character looks toward it. Click or tap and it changes expression. You can try the interaction before choosing how to add it to your site.

## Quick start

1. Unzip the skill and keep the `portrait-mascot` folder together. For a personal Codex installation, place it in `~/.codex/skills/` and open a new chat. In another file-aware coding assistant, open the folder and ask it to follow [SKILL.md](./SKILL.md).
2. Attach a clear, well-lit photo of one person with their whole face visible. A straight-on portrait works best. If you start without a photo, the skill asks for one.
3. Send this prompt. Add a style if you have one in mind.

   > Use portrait-mascot to turn this photo into a friendly illustrated mascot. Let me try it before I choose where to put it.

## How it works

**Draw the character.** The assistant uses the photo as a visual reference and creates two transparent WebP sprite sheets. Each sheet is a three-by-three grid. `directions.webp` holds the forward pose and eight gaze directions. `reactions.webp` holds nine expressions, from a blink to a dizzy face. The assistant checks gaze direction and shoulder alignment so the character stays in place when its expression changes.

**Try the interaction.** The assistant builds a self-contained HTML preview with both images embedded. Open it in the assistant’s interactive preview when available, or open `preview.html` in a browser. Move the pointer to either side of the face, then click or tap. You can also focus the mascot with Tab and press Enter or Space.

**Choose where it goes.** With the preview, the assistant asks which platform you use. If you already named one for this mascot, it goes straight to that handoff. Each option comes with the code or package and steps to install, place, and test it.

| Destination | What you receive |
| --- | --- |
| Framer | A complete `PageMascot.tsx` Code Component. Place it on the canvas and upload the two WebPs through its Directions and Reactions controls. |
| Webflow | A snippet for a Code Embed element, with instructions for uploading the sheets to Assets and connecting their URLs. |
| WordPress | For plugin-enabled sites, an installable plugin ZIP containing the artwork and a shortcode you can place in a page or post. |
| Landing page | A paste-ready HTML embed, or an implementation adapted to the framework your site already uses. |

## Why use it?

- **Check the likeness in motion.** The preview lets you spot a gaze that points the wrong way or a shoulder that jumps between expressions before publishing.
- **Reuse the artwork.** The same two WebPs work across all four destinations. Moving a portfolio from Framer to another builder only changes the integration.
- **Keep the live site independent of AI.** The browser chooses a frame from the finished artwork. Visitor interactions require no image-generation service or API key.
- **Share a working preview in one file.** Both sheets travel inside `preview.html`, so someone reviewing the mascot can open it locally. The original face photo stays out of the published assets.

## Requirements

Creating fresh artwork requires an image tool that accepts a reference photo. If your assistant lacks one, it can provide prompts for your chosen image editor and resume when you return the sheets. The bundled preview builder uses Python 3 and its standard library.

If you already have the two finished WebPs, run this from the skill folder with their file paths and a new output directory:

```sh
python3 render.py directions.webp reactions.webp my-mascot-preview
```

Open `my-mascot-preview/preview.html` to try the character. The same directory contains `embed.html` for a standalone HTML page.

The portrait workflow builds on [Page Mascot](https://koboyo.com/page-mascot).

Made with love by Mubasil
