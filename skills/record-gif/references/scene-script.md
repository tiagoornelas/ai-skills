# Scene Script

> **Central thesis**: the scene is one function that records, acts at a human pace, and returns when each key moment happened, so the edit cuts on facts instead of guesses.

---

## When to consult

- Writing the scene that `playwright-cli run-code --filename` runs.
- Labeling a sped-up wait, hiding a mark, or scripting a backend for the recording.

---

## 1. Template

`run-code` takes a single function expression: no `require`, `import`, or `process`. Write absolute paths into the file.

```js
async page => {
  const W = 800, H = 600, out = '/abs/path/to/scratchpad/raw.webm';
  const t0 = Date.now(), moments = {};
  const mark = name => { moments[name] = (Date.now() - t0) / 1000; };

  await page.goto('http://127.0.0.1:5173/chat');
  await page.screencast.start({ path: out, size: { width: W, height: H } });
  mark('start');

  const box = page.getByRole('textbox', { name: 'Message' });
  await box.pressSequentially('A question a real user would type', { delay: 45 });
  await page.getByRole('button', { name: 'Send' }).click(); mark('sent');

  await page.getByText('Short reply').waitFor(); mark('short_reply');
  await page.waitForTimeout(2000); mark('short_reply_read');

  await page.getByText('Full answer').waitFor({ timeout: 40000 }); mark('full_answer');
  await page.waitForTimeout(2500); mark('end');

  await page.screencast.stop();
  return moments;
}
```

- Load the page in the scene, after the CLI `resize`, and start the recording once it is ready, so the gif opens on the screen of the point at the full size, not on a load.
- Act the way a user does (the app's own send button or key), wait on what the viewer sees (`getByText`, `getByRole`), never on fixed sleeps, and pause after each key moment long enough to read it: about 2 s, plus 1 s per extra line of text.
- The returned seconds count from the start of the recording, which matches the video's time closely; confirm the cuts on the contact sheet.

## 2. Label a Sped-Up Wait

Show the label while the wait lasts and remove it when the wait ends; then speed up exactly that stretch in `make-gif.sh`. The label says that time runs faster, not by how much, so it stays true whatever speed the edit picks. The label rides in the video, so no text filter is needed in ffmpeg.

```js
const label = await page.screencast.showOverlay(
  '<div style="position:absolute;top:12px;right:12px;padding:4px 10px;border-radius:6px;' +
  'background:rgba(0,0,0,.7);color:#fff;font:600 14px system-ui">⏩ sped up</div>');
mark('wait');
await page.getByText('Full answer').waitFor({ timeout: 40000 });
await label.dispose(); mark('full_answer');
```

Overlays never take clicks, so the scene keeps acting while one shows.

## 3. Hide a Mark

For a mark the represented environment does not show, register before `goto` a script that hides it whenever it appears:

```js
await page.addInitScript(() => {
  const hide = () => document.querySelectorAll('span,div').forEach(e => {
    if (e.childElementCount === 0 && /^staging$/i.test(e.textContent.trim())) e.style.display = 'none';
  });
  new MutationObserver(hide).observe(document, { subtree: true, childList: true });
});
```

## 4. Simulated Backend

Script only what the point needs, keep the frontend real, and match timing to real measurements (a median from logs or metrics) when timing is part of the point. Before `goto`, abort every outside request the stand-in does not answer, so the real frontend never reaches a real service (a token refresh, analytics, a write):

```js
await page.route(url => !url.href.startsWith('http://127.0.0.1:'), route => route.abort());
```

Let through any host the page needs only to look right, such as a font host. Register this route first: Playwright runs the most recently registered matching route, so the specific routes below still answer.

- **Whole responses, with a delay**: intercept in the scene, before `goto`:

  ```js
  await page.route('**/api/answer', async route => {
    await new Promise(r => setTimeout(r, 1500));
    await route.fulfill({ json: { text: 'Scripted answer' } });
  });
  ```

- **A stream whose events arrive over time** (server-sent events, chunked text): `route.fulfill` sends the body at once, so serve the frontend build from a small local server that writes each event after its own delay, and point the build's API base at it.
- Stop the server when the recording is done.

## 5. Log In by Hand

For a test or production environment: open the session headed (`playwright-cli -s=<session> open <url> --headed`) only after the user agreed, let them log in, then `resize` and run the scene in that same session. The session's state stays in the browser; never save it to a file.
