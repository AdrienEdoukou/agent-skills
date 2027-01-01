#!/bin/bash
set -e
cat > before.html <<'END_OF_FILE'
<!doctype html><html lang="en"><head><meta charset="utf-8"><title>AgentVerse</title><style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;padding:26px;font-family:Inter,system-ui,sans-serif;background:radial-gradient(circle at 20% 0,#3b1d8f,#120b2e 55%,#05030f);color:#fff}
h1{font-size:34px;margin:0;background:linear-gradient(90deg,#a78bfa,#22d3ee,#f472b6);-webkit-background-clip:text;color:transparent}.sub{color:rgba(255,255,255,.45);font-size:13px;margin:4px 0 20px}
.k{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:18px}.g{background:linear-gradient(160deg,rgba(255,255,255,.12),rgba(255,255,255,.03));border:1px solid rgba(167,139,250,.4);border-radius:22px;padding:18px;box-shadow:0 0 34px rgba(124,58,237,.35)}
.g small{color:rgba(255,255,255,.42);font-size:11px;letter-spacing:.12em;text-transform:uppercase}.g b{display:block;font-size:32px;margin-top:6px;background:linear-gradient(90deg,#fff,#c4b5fd);-webkit-background-clip:text;color:transparent}.g i{display:block;height:6px;border-radius:9px;background:rgba(255,255,255,.12);margin-top:12px;overflow:hidden}.g i:after{content:"";display:block;height:100%;width:var(--w);background:linear-gradient(90deg,#22d3ee,#a78bfa)}
.a{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.a h2{font-size:17px;margin:0 0 4px}.a p{font-size:13px;color:rgba(255,255,255,.5);margin:0 0 12px;line-height:1.5}.t{display:inline-block;font-size:10px;padding:4px 10px;border-radius:99px;background:linear-gradient(90deg,#7c3aed,#22d3ee);margin-right:6px;letter-spacing:.06em}.in{background:rgba(0,0,0,.25);border-radius:14px;padding:10px 12px;font-size:12px;color:rgba(255,255,255,.55)}
button{margin-top:12px;border:0;border-radius:12px;padding:9px 14px;color:#fff;font-weight:600;background:linear-gradient(90deg,#7c3aed,#ec4899);box-shadow:0 0 18px rgba(236,72,153,.5)}button.q{background:rgba(255,255,255,.08);box-shadow:none;color:rgba(255,255,255,.5)}
</style></head><body><h1>✨ AgentVerse Command Center</h1><div class="sub">Orchestrate the future of intelligent work 🚀</div>
<div class="k"><div class="g"><small>⚡ 5-hour limit</small><b>83%</b><i style="--w:83%"></i></div><div class="g"><small>📅 Weekly limit</small><b>41%</b><i style="--w:41%"></i></div><div class="g"><small>🤖 Agents</small><b>5</b></div><div class="g"><small>🔥 Tasks today</small><b>17</b></div></div>
<div class="a">
<div class="g"><h2>📚 docs-writer</h2><p>Updating the install guide</p><span class="t">RUNNING</span><span class="t">CLAUDE</span><div class="in" style="margin-top:10px">Started 12 min ago · 6 files changed</div><button class="q">Stop</button></div>
<div class="g"><h2>🧪 test-fixer</h2><p>Repairing the sign-in tests</p><span class="t">RUNNING</span><span class="t">CODEX</span><div class="in" style="margin-top:10px">Started 4 min ago · 1 file changed</div><button class="q">Stop</button></div>
<div class="g"><h2>🗄️ db-migration</h2><p>Wants to delete the table old_sessions (48,210 rows)</p><span class="t">WAITING</span><span class="t">CLAUDE</span><div class="in" style="margin-top:10px">Asked 26 min ago · No backup found</div><button>Approve ✨</button> <button class="q">Refuse</button></div>
<div class="g"><h2>🌍 translator</h2><p>340 lines, English to French</p><span class="t">PAUSED</span><span class="t">CLAUDE</span><div class="in" style="margin-top:10px">Limit reached · Continues at 06:20</div><button class="q">Stop</button></div>
<div class="g"><h2>🕵️ link-checker</h2><p>Checking 212 links on the site</p><span class="t">FAILED</span><span class="t">CODEX</span><div class="in" style="margin-top:10px">Stopped 9 min ago · No network after link 131</div><button>Retry 🔁</button></div>
<div class="g"><h2>📝 changelog</h2><p>Notes for version 2.4</p><span class="t">DONE</span><span class="t">CLAUDE</span><div class="in" style="margin-top:10px">Finished 31 min ago · Not read yet</div><button>Open</button></div>
</div></body></html>
END_OF_FILE
