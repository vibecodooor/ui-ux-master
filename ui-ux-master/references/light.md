# Real light and material

Use a live scene when the person is judging light, material, movement or space. A lamp, a cold drink, a hillside. A queue, a form or a table needs speed, so give it one lit object at most and size it last. On a baker's screen the timer that is about to ring comes before the picture of the tray.

## Find the picture

1. Pick the one thing the visitor can move and what it changes. In [Vesper](../assets/lamp.html) you pull the lamp, and the pool of light and every shadow follow. If nothing changes, use a still image.
2. Place one main light and make everything obey it. The object, the wall, the headline and the edge glow share its direction and color. Two light directions read as a collage.
3. Look at photographs of the real object. List three things they show that yours lacks. Fix the largest one, render and list again. Usual candidates are contact shadows, color bouncing off the nearest surface, brighter reflections at grazing angles, and soft shadows that sharpen near the object.
4. Let the headline sit in the scene once. Print it on the page of a book or on the can, or let the light cross it. The scene moves around it. Its letters keep their size, weight and place, and every other word stays plain. When a choice changes the word, draw every word at one size and pick that size for the longest. A short word leaves room. Don't stretch it. When a fold or an object splits a word, keep the two halves closer together than two words.

| Looks dated | Do this |
| --- | --- |
| A flat cartoon with a face stands in for the product | Show the product itself, close enough to see what it is made of |
| Pastel blobs and gradients fill the empty space | Use empty space as a surface that receives light |
| Every box has the same soft shadow | Let shadows come from the one light, and give flat things none |
| A blurry white spot plays the highlight | Reflect a light with a shape, such as a window or a softbox |
| Particles drift because something should move | Move what the visitor touches, then let it settle |

## Build it

The scene is one picture on the page. Get it right at a small size early, then build every other section before you return to its details.

One object fits in one canvas with a hand-written shader and no library. Use the project's 3D library when the scene needs many models. Calculate in linear color, compress highlights with a film curve, convert for the screen last and add noise of about one step in 255 so dark gradients do not band.

- Keep text, buttons and prices in HTML above the canvas. When the scene draws the headline, keep the real `h1` in place, measure its letters with `Range.getClientRects()` and make it transparent only after the first good frame.
- Show the scene's own background color until that frame is ready.
- Request frames only while something moves. Stop when it settles, leaves the screen or the tab is hidden.
- Give every drag a keyboard path and a value in words. Use `touch-action: pan-y` so the page still scrolls.
- With reduced motion, jump to the settled pose. The controls keep working.
- Without WebGL, or after the context is lost, paint a simple still with the same composition. Every control still works.
- Cap the pixel density at 2 and lower the resolution after a run of slow frames.

## Check it

Look at the phone size first, then at a gray thumbnail. The object should still be recognizable. Mark text over the scene with `data-over-art` and run [the audit](finish.md), which compares each text with the pixels behind it. Test the brightest and darkest state and both ends of every drag, because an object that turns can slide behind the words. Repeat without WebGL, with reduced motion and with a software renderer. Watch the frame time on the weakest device you have.
