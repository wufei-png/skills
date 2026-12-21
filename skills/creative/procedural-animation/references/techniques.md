# Choose motion by its cause

Find an existing shot with comparable motion. Reuse its timing or simulation, then locate the new artwork's contact points, masks, light sources and depth boundaries. A tool that renders a convincing surface still needs the shot's geometry.

| Action | Start with | Check in motion |
| --- | --- | --- |
| A rigid prop swings, falls or turns | Rotate about the support or centre of mass. Use a drawing from another view or a baked 3D pose when the visible side changes. | Track a distinctive mark. Keep its shape and account for where it disappears behind an edge. |
| Fingers meet an object | Separate near fingers, the object and the far hand. Align their contact before timing the reach and release. | Step across contact. Look for changes in handedness, gaps, sliding grips and lost nail edges. |
| A liquid hits a surface | Advance the stream from the moving outlet. Drive waves from the impact point, contain them at the boundary and sample reflections from the displaced surface. | Check the last drop after the outlet withdraws. Keep solid rims and nearby skin stable. |
| Wind, rain or steam crosses a scene | Split depth layers. Use a shared wind direction, local attachment points and masks for foreground cover. | Rain should pass behind shelter. A plume should leave its source before it drifts. Keep anchored edges fixed. |
| Light changes across a space | Connect visible emitters, reflected light and cast shadows. Mask each receiving surface. | Check occlusion as an object passes through. Compare the darkest frame with the original for lost detail. |
| Pigment spreads or a drawing becomes a scene | Reveal the existing marks with a textured arrival-time map. For an expanding reveal, cover the whole destination before the edge reaches it. | Scrub the middle and all four edges. Distinguish an intentional gap in the artwork from a hole in the moving mask. |
| Time passes between two views | Match a repeated gesture, eyeline or landmark. Let weather, wear or reflected light carry part of the transition. | Check both silhouettes during the overlap. Hold the final state long enough for the change to register. |

## Compare implementations

Keep the artwork, framing, duration and audio fixed. Compare the current method with one candidate on the hardest moment. Check the visible gain, repeatable seeking, render time, offline assets, dependency size and the license for the version under consideration. Prefer the simpler implementation when the results match.

Choose a reference only for the relevant effect. These tools are optional.

- For image distortion, compare [Paper Shaders Water](https://shaders.paper.design/water) with the renderer's displacement support. For compositing, check existing [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) or [PixiJS filters](https://github.com/pixijs/filters).
- For strokes, compare [p5.brush](https://github.com/acamposuribe/p5.brush) with path reveals. For pigment transport, evaluate [Washes](https://github.com/castavridis/washes-js) on a small paper region.
- For layered weather, see [Animated Pixel Backgrounds](https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/animated-pixel-backgrounds/SKILL.md). For moving smoke, examine [WebGL Fluid Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation). Check how to reset the simulation and advance it by a known interval.
- For collisions, changing viewpoints or fluid spill, consider baking poses, masks or a transparent pass in [Blender](https://docs.blender.org/manual/en/latest/physics/fluid/index.html). Keep the rest of the shot in its existing renderer.
