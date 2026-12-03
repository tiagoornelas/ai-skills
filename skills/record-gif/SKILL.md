---
name: record-gif
description: >-
  Records a short gif of a web screen or flow, framed on the one point the
  user wants to show: a small viewport, only the moments that prove the point
  at real speed, waits sped up with a visible label, and the key frames
  checked before delivery. Records in a local app with a simulated backend,
  a test environment, or production with the user's authorization, and always
  says what is real and what is scripted. Serves announcements, pull
  requests, validations, and documentation, and delivery evidence only when
  the user asks for a gif. Triggered when the user asks for a gif, an
  animated capture, or a short recording of a screen or flow.
argument-hint: "[the point to show, and where it will be posted]"
---

# Record Gif

A gif works when a viewer sees the point at a glance, in a chat or a pull request, at the size it is posted. A large screen with the point somewhere in it fails, however faithful it is. Every choice below serves the point.

`<skill>` is the directory this skill loaded from.

## 1. Pin the Point

- Write the point in one sentence the viewer could confirm by watching: "the short reply appears in under 2 s and is replaced by the full answer". Agree on it with the user when the request leaves it open.
- Frame only what proves it: the gif starts where the point starts (the screen already open, already logged in) and ends once the result has been on screen long enough to read.
- Size: 800×600 unless the user or the destination asks for another. A small viewport keeps text legible where gifs are shown.

## 2. Choose Where to Record

| Where | When | What it takes |
| :--- | :--- | :--- |
| **Local, with a simulated backend** | The real environment needs a login an automated browser cannot do (single sign-on often blocks it), or recording there would write real data | The project's real frontend build, served against a local stand-in that scripts the responses and their timing, matched to real measurements when timing is part of the point |
| **Test environment** | The user can log in there | The user logs in by hand in a headed session; then the scene runs in that same session |
| **Production** | Only with the user's authorization, given after you name the real data the recording creates and in whose account | Same as a test environment |

- **Never type credentials**, as [`browser-test`](../browser-test/SKILL.md#safety) rules. A login happens by the user's hand in a headed session they agreed to open.
- **Delivery evidence**: when [`provide-evidence`](../provide-evidence/SKILL.md) asks for a gif, its [proof standards](../provide-evidence/references/evidence-dossier.md#reviewer-questions) then win over this table: the attested commit, the user's real path, and a simulated backend only where those standards allow a mock.

## 3. Record

- Follow [`browser-test`](../browser-test/SKILL.md) for the tool, the session, and safety. Record only with Playwright's own Chromium, never with another browser installed on the machine, so the recording never runs in the user's own browser or profile.
- Open the session, then `playwright-cli -s=<session> resize <W> <H>`; the scene then loads the page (`goto`) before it starts recording. A viewport set inside the scene, or a recording started on a page loaded before the resize, leaves a gray band in the video.
- Write the scene as a file and run it with `playwright-cli -s=<session> run-code --filename=<scene.js>`, following [scene-script.md](references/scene-script.md): it records at the same size, types at a human pace, and returns the time of each key moment. Save the command's output to a file: the moments are under its `### Result` heading.
- **Honest touch-ups only**: hide only marks that the environment the gif represents does not show (a staging badge in a gif of the production experience), and tell the user what you hid. Never alter the behavior the point is about.

## 4. Edit

```bash
<skill>/scripts/make-gif.sh <video.webm> <out.gif> --segments 0-4.9,4.9-10@4,10-end [--width PX] [--fps 12]
```

- Keep the moments that prove the point at real speed. Speed up only waits, each under the scene's on-screen label ([scene-script.md](references/scene-script.md#label-a-sped-up-wait)), so no viewer mistakes the timing.
- Segments must follow each other without gaps. Remove a stretch (`--allow-cut`) only where time is not part of the point, and tell the user what was removed.
- Cut points come from the moments the scene returned, confirmed on the frames in step 5: the video can drift from them by a fraction of a second. The script prints where each segment starts in the gif, which places every moment on the gif's own clock.
- Check the size against the destination's attachment limit; when over, speed the waits up more, then lower `--fps`, then `--width`.

## 5. Check Before Delivering

```bash
<skill>/scripts/contact-sheet.sh <out.gif> <sheet.png> <second>... [--cols 3]
```

Look at the sheet, at the seconds where each key moment should be in the gif, and at one frame at full size. The point must be visible in the frames and the text readable at the gif's size, and no frame may show a secret, a token in a URL, or another person's data; otherwise fix the scene or the cuts and record again.

## 6. Deliver

- Hand the gif over with [`let-me-see-it`](../let-me-see-it/SKILL.md): open it in a web browser for the user (`open -a Safari <gif>` on macOS, whose Preview does not animate gifs reliably) and reveal the file for them to attach (`open -R <gif>` on macOS).
- Say plainly what is real (the screen, the behavior) and what is not (scripted content or timing, a sped-up stretch, a hidden mark), with the size, duration, and dimensions. When anything is scripted, removed, or hidden, propose a one-line caption for the post, so its viewers know too.
- Close the browser session and stop every server you started, per [`browser-test`](../browser-test/SKILL.md#5-close-and-report).

## References

| Reference | Load when… |
| :--- | :--- |
| [scene-script.md](references/scene-script.md) | Writing the scene: the recording template, the speed label, hiding a mark, and a simulated backend. |

---

## Success Validation

- [ ] The point was one sentence, and the gif shows only what proves it, at 800×600 or the size asked for.
- [ ] The environment matched the table; no credential was typed, and production was used only with authorization after naming the data it creates.
- [ ] It was recorded with Playwright's own Chromium, after the CLI `resize`, at the same size as the viewport.
- [ ] Only waits were sped up, each under an on-screen label, no time was removed unannounced, and the size fits the destination.
- [ ] The contact sheet and a full-size frame showed the point, legible, with no secret or other person's data, before delivery.
- [ ] The user got the gif through `let-me-see-it` with what is real and what is not, a caption when anything was not, and every session and server started was closed.
