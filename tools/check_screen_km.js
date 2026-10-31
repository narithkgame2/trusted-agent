const { spawn } = require('child_process');
const path = require('path');

const FILE_URL = 'file://' + encodeURI(path.resolve(__dirname, '..', 'index.html')) + '?km';

function cdpSend(ws, method, params = {}) {
  return new Promise((resolve, reject) => {
    const id = Math.floor(Math.random() * 1000000);
    const handler = (event) => {
      try {
        const msg = JSON.parse(event.data);
        if (msg.id === id) {
          ws.removeEventListener('message', handler);
          if (msg.error) reject(msg.error);
          else resolve(msg.result);
        }
      } catch (err) {}
    };
    ws.addEventListener('message', handler);
    ws.send(JSON.stringify({ id, method, params }));
  });
}

async function evalInBrowser(ws, expression) {
  const res = await cdpSend(ws, 'Runtime.evaluate', {
    expression,
    returnByValue: true,
    awaitPromise: true
  });
  if (res.exceptionDetails) {
    throw new Error(JSON.stringify(res.exceptionDetails));
  }
  return res.result ? res.result.value : undefined;
}

async function main() {
  const chromePath = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  const chrome = spawn(chromePath, [
    '--headless=new',
    '--remote-debugging-port=9222',
    '--user-data-dir=/tmp/ta-audit-profile-' + Date.now(),
    '--no-first-run',
    '--no-default-browser-check',
    '--allow-file-access-from-files',
    '--disable-gpu',
    FILE_URL
  ]);

  await new Promise(r => setTimeout(r, 2000));

  let targets;
  for (let i = 0; i < 15; i++) {
    try {
      const resp = await fetch('http://127.0.0.1:9222/json');
      targets = await resp.json();
      break;
    } catch (e) {
      await new Promise(r => setTimeout(r, 500));
    }
  }

  const pageTarget = targets.find(t => t.type === 'page' && t.url && t.url.includes('index.html'));
  if (!pageTarget || !pageTarget.webSocketDebuggerUrl) {
    throw new Error('Could not find page target in Chrome');
  }

  const ws = new WebSocket(pageTarget.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.onopen = resolve;
    ws.onerror = reject;
  });

  await cdpSend(ws, 'Runtime.enable');

  // Ensure Khmer mode is active
  await evalInBrowser(ws, `
    state.kmUnlocked = true;
    state.lang = 'km';
    save();
    loadVoices();
    render();
    kmWatch();
  `);

  await new Promise(r => setTimeout(r, 500));

  const kmReady = await evalInBrowser(ws, `window.KM_READY || []`);
  console.log('window.KM_READY in browser:', kmReady);

  const report = {};

  for (const lessonIdx of kmReady) {
    const lessonTitle = await evalInBrowser(ws, `LESSONS[${lessonIdx}] ? LESSONS[${lessonIdx}].title : 'Unknown'`);
    console.log(`\n======================================================`);
    console.log(`Auditing Lesson ${lessonIdx + 1} (index ${lessonIdx}): "${lessonTitle}"`);
    console.log(`======================================================`);

    // Start lesson at beginning
    await evalInBrowser(ws, `startLesson(${lessonIdx}, 0);`);
    await new Promise(r => setTimeout(r, 250));

    const totalCards = await evalInBrowser(ws, `lsess.cards.length`);
    console.log(`Total cards to inspect: ${totalCards}`);

    const lessonViolations = [];

    for (let cIdx = 0; cIdx < totalCards; cIdx++) {
      // Small pause to allow DOM mutation observer / kmPass to complete
      await new Promise(r => setTimeout(r, 120));

      const cardInfo = await evalInBrowser(ws, `
        (() => {
          const c = lsess.cards[lsess.n];
          const clone = document.body.cloneNode(true);

          // 1. Exclude photo credits, source titles, top stats bar, audio player elements, and role play lines
          // (per instructions: "except role play lines, photo credits and source titles")
          clone.querySelectorAll('.at-photo figcaption, .at-src, #topStats, .audio-ctl, .at-client, .say, .ls-say-card, .ls-model-txt, .say-them, .say-you, script, style').forEach(el => el.remove());

          // Allowed domain terms, acronyms, proper names, and report source titles
          const allowed = new Set([
            'realestate', 'realestate.com.kh', 'reakh', 'bkk', 'bkk1', 'bkk2', 'bkk3',
            'cgt', 'spa', 'phnom', 'penh', 'cambodia', 'usd', 'km', 'kh', 'sqm', 'br',
            '1br', '2br', '3br', 'yr', 'condo', 'investment', 'guide', 'report',
            'dara', 'alex', 'agent', 'client', 'part'
          ]);

          const walker = document.createTreeWalker(clone, NodeFilter.SHOW_TEXT, null);
          const runs = [];
          while (walker.nextNode()) {
            const txt = walker.currentNode.nodeValue.trim();
            if (!txt) continue;

            const words = txt.split(/\\s+/);
            let curRun = [];
            for (const rawW of words) {
              const cleanW = rawW.replace(/[^a-zA-Z]/g, '').toLowerCase();
              if (cleanW && !allowed.has(cleanW)) {
                curRun.push(rawW);
                if (curRun.length >= 4) {
                  runs.push({ snippet: txt, run: curRun.join(' ') });
                  curRun = [];
                }
              } else {
                curRun = [];
              }
            }
          }

          return {
            n: lsess.n,
            type: c ? c.type : null,
            runs
          };
        })()
      `);

      if (cardInfo.runs && cardInfo.runs.length > 0) {
        console.log(`  [FAIL] Card ${cIdx + 1}/${totalCards} (${cardInfo.type}): Found ${cardInfo.runs.length} English run(s):`);
        for (const r of cardInfo.runs) {
          console.log(`         "${r.run}" in snippet "${r.snippet.slice(0, 80)}"`);
        }
        lessonViolations.push({ card: cIdx + 1, type: cardInfo.type, runs: cardInfo.runs });
      } else {
        console.log(`  [PASS] Card ${cIdx + 1}/${totalCards} (${cardInfo.type})`);
      }

      // Advance to next card if not at end
      if (cIdx < totalCards - 1) {
        await evalInBrowser(ws, `
          if (lsess && lsess.n < lsess.cards.length - 1) {
            lsess.n++;
            enterCard();
            render();
          }
        `);
      }
    }

    report[lessonIdx] = {
      title: lessonTitle,
      totalCards,
      passed: lessonViolations.length === 0,
      violations: lessonViolations
    };
  }

  // Teardown
  ws.close();
  chrome.kill();

  console.log('\n======================================================');
  console.log('=== REAL SCREEN AUDIT SUMMARY ===');
  console.log('======================================================');
  let allPassed = true;
  for (const [idx, res] of Object.entries(report)) {
    const status = res.passed ? 'PASSED' : 'FAILED';
    if (!res.passed) allPassed = false;
    console.log(`Lesson ${Number(idx) + 1} ("${res.title}"): ${status} (${res.totalCards} cards inspected, ${res.violations.length} violations)`);
  }

  if (!allPassed) {
    console.error('\nScreen check FAILED for one or more ready lessons.');
    process.exit(1);
  } else {
    console.log('\nAll ready lessons PASSED the real screen check with 0 violations!');
    process.exit(0);
  }
}

main().catch(err => {
  console.error('Audit failed with error:', err);
  process.exit(1);
});
