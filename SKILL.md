---
name: portrait-mascot
description: Create a cursor-following WebP portrait mascot, preview it, then deliver platform-specific code or an installable package with instructions for a landing page, WordPress, Framer, or Webflow.
---

# Portrait mascot

## Start with the face

Use the attached reference if one person is clearly visible. Otherwise ask “Please attach a clear, well-lit photo showing your whole face. A straight-on headshot works best.” Wait for the photo. If several people are visible ask which person. Use a friendly head-and-shoulders illustration by default. Honor any requested style.

## Deliver WebPs first

Use an available reference-image generation tool. If the host lacks one, offer a connected image tool or give the two prompts below for use with the user's chosen image editor and resume with the returned sheets. Obtain permission before sending the face to an additional external service. Keep the photo outside public assets.

1. Condition on the portrait. Request a transparent square PNG, exact 3×3 equal cells, one illustration per cell, fixed shoulders, scale and baseline, generous margins, no labels or grid lines. Use viewer-relative head directions in reading order: upper left, up, upper right, left, forward, right, lower left, down, lower right.
2. Condition on the first sheet and reference. Keep the same identity, palette, body, camera and framing. Request nine forward-facing expressions in reading order: blink, heart, sparkle, surprise, wink, bashful, sleepy, dizzy, delighted. Use true transparent output if supported.
3. Prefer the installed Page Mascot builder when available to align and verify the sheets. Otherwise inspect the PNGs, align matching shoulder anchors across cells and sheets without individually scaling the expressions, and export two equal-size lossless RGBA WebPs using Pillow. Confirm actual transparency, square grid cells, left/right direction and stable shoulders by viewing individual cells and flipping between sheets. Correct drift or clipping before handoff. Deliver directions.webp and reactions.webp.

## Run the preview

Run `python3 <skill>/render.py <directions.webp> <reactions.webp> <new-output-folder>`. It produces a standalone preview.html and an HTML embed with both images included. Open the preview with the host's available interactive HTML artifact, in-app browser, or editor preview. In an artifact host, pass the complete HTML including its script. In an IDE preview that requires HTTP, serve only the output folder on loopback and open its preview.html there. If inline execution is unavailable, give the user the standalone file to open in a browser. A still image alone cannot demonstrate interaction. Test left/right gaze and click, tap or keyboard reaction. Let the user try it.

## Add the chosen integration

In the same reply as the interactive preview, ask “Where would you like to add this mascot: a landing page, WordPress, Framer, or Webflow?” Wait for the user's choice. Treat an older site's platform as background. If the user explicitly chose a destination for this particular mascot, proceed with that choice immediately. If they only want the preview, finish there.

On their answer, reuse the approved artwork and preview. Produce the actual complete code or package for the selected platform. Honor their preferred format. Default to one paste-ready file for builders or an installable ZIP for a plugin-enabled WordPress site. Include the two WebPs when the integration references separate files. Give numbered installation steps naming the exact file to copy or upload, where it goes, how to place the mascot, and how to test gaze and tap. For a multi-file handoff include those steps inside the ZIP. Link the working files in the reply. Check paths, archive contents and behavior before handoff, and identify any live-builder check still needed.

- **Webflow** — paste the generated embed.html into a Code Embed. For the builder's character limit, upload both WebPs to Assets and replace the two data URLs with their asset URLs before delivering the snippet. Preview and test on staging.
- **HTML / AI-built landing page** — insert the embed in the actual section, or adapt it to the site's component system. For strict CSP use the project's external script mechanism. Preserve document-level pointer tracking.
- **WordPress** — for a site that allows plugin installation, build a plugin ZIP with a single enclosing folder, a PHP entry point with a plugin header, bundled WebPs and browser script. Register a shortcode such as `[portrait_mascot]`, enqueue the script with WordPress APIs, and resolve asset URLs relative to the plugin. Explain Plugins → Add Plugin → Upload Plugin, activation, insertion via a Shortcode block, then Preview. If plugins are unavailable, check whether their site allows scripts in Custom HTML before choosing that route. Provide the supported alternative based on their permissions.
- **Framer** — deliver one complete PageMascot.tsx Code Component using React and framer imports. Translate the preview's angle mapping and reaction sequence, attach listeners in useEffect with cleanup, and expose Directions and Reactions WebP file controls, size and an accessible label via addPropertyControls. Keep browser globals inside effects or handlers. Give the user the two upload mappings. Avoid the external page-mascot npm import that failed in this workflow.

Original mascot workflow: [Page Mascot](https://koboyo.com/page-mascot).
