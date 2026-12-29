export function Theme() {
  return (
    <style>{`@font-face {
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url('/fonts/eb-garamond-latin-600-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 600;
  font-display: swap;
  src: url('/fonts/eb-garamond-vietnamese-600-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-latin-400-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 400;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-vietnamese-400-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-latin-700-normal.woff2') format('woff2');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;
}

@font-face {
  font-family: 'Be Vietnam Pro';
  font-style: normal;
  font-weight: 700;
  font-display: swap;
  src: url('/fonts/be-vietnam-pro-vietnamese-700-normal.woff2') format('woff2');
  unicode-range: U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB;
}
:root {
  color-scheme: light;
  --paper: #f6f6f7;
  --surface: #fff;
  --ink: #19191f;
  --muted: #53535e;
  --primary: #c1122d;
  --soft: #fff1f3;
  --edge: #dfdfe4;
  --control: #9696a0;
  --amber: #8a440a;
  --amber-soft: #fff5e5;
  --red: #982a30;
  --red-soft: #fff0ef;
  --green-light: #08784b;
  --nav-text: #41414b;
  --font: "Be Vietnam Pro", "Segoe UI", system-ui, sans-serif;

  --mono: ui-monospace, Consolas, monospace;
  --ease-out: cubic-bezier(.23, 1, .32, 1);
}

* { box-sizing: border-box; }
[hidden] { display: none !important; }
body { margin: 0; background: var(--paper); color: var(--ink); font: 1rem/1.55 var(--font); }
h1, h2, h3, p, dl, dd { margin: 0; }
h1, h2 { font-family: var(--font); font-weight: 700; line-height: 1.1; }
h1 { font-size: clamp(2rem, 3vw, 2.75rem); letter-spacing: -.045em; text-wrap: balance; }
h2 { font-size: clamp(1.3rem, 2vw, 1.55rem); letter-spacing: -.025em; }
h3 { font-size: 1.08rem; line-height: 1.35; }
a { color: var(--primary); }
button, input, select, textarea { font: inherit; }
button, summary, input[type="radio"], input[type="checkbox"], input[type="file"], select { cursor: pointer; }
:focus-visible { outline: 3px solid var(--primary); outline-offset: 3px; }
[tabindex="-1"]:focus { outline: none; }
code, pre { font-family: var(--mono); }
pre { margin: 0; white-space: pre-wrap; overflow-wrap: anywhere; font-size: .875rem; }
.shell { width: min(100% - 48px, 1160px); margin-inline: auto; }
.skip { position: fixed; z-index: 2; top: 12px; left: 12px; background: var(--surface); padding: 10px 16px; transform: translateY(-160%); }
.skip:focus { transform: none; }
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
.topbar { background: var(--surface); color: var(--nav-text); border-bottom: 1px solid var(--edge); }
.brand-mark { width: 31px; height: 32px; background: var(--primary); clip-path: polygon(24% 0, 57% 0, 36% 67%, 100% 67%, 89% 100%, 0 100%); }
.topbar-inner { min-height: 68px; display: flex; align-items: center; justify-content: space-between; gap: 16px; padding-block: 8px; }
.brand { display: inline-flex; align-items: center; gap: 11px; min-height: 44px; color: var(--ink); text-decoration: none; font-size: 1.45rem; font-weight: 750; }
.brand:focus-visible { outline-color: var(--primary); }
.connection { display: flex; align-items: center; gap: 8px; font-size: .875rem; }
.connection::before { content: ""; inline-size: 8px; block-size: 8px; flex: 0 0 8px; border-radius: 50%; background: var(--nav-text); }
.connection[data-state="online"]::before { background: var(--green-light); }

main { padding-block: clamp(24px, 4vw, 48px) 52px; }
.page-heading p { margin-top: 10px; color: var(--muted); }
.page-heading { margin-bottom: 28px; }
.workspace { display: grid; grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr); gap: 28px; align-items: start; }
.work, .work > section, .field-grid > div { min-width: 0; }
.panel { background: var(--surface); border: 1px solid var(--edge); border-radius: 12px; }
.panel-body, .panel-footer { padding: clamp(16px, 3vw, 28px); }
.panel-body > * + * { margin-top: 18px; }
.panel-footer { display: flex; justify-content: space-between; align-items: end; gap: 16px; background: var(--paper); border-top: 1px solid var(--edge); border-radius: 0 0 11px 11px; }
fieldset { border: 0; padding: 0; margin-inline: 0; min-inline-size: 0; }
.source-picker { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px; }
.source-picker label { position: relative; display: grid; cursor: pointer; }
.source-picker input { position: absolute; opacity: 0; inset: 0; margin: 0; width: 100%; height: 100%; }
.source-picker span { display: grid; place-items: center; min-height: 44px; padding: 5px 8px; border: 1px solid var(--control); border-radius: 7px; text-align: center; }
.source-picker input:checked + span { background: var(--soft); border-color: var(--primary); color: var(--primary); font-weight: 700; box-shadow: inset 0 0 0 1px var(--primary); }
.source-picker input:focus-visible + span { outline: 3px solid var(--primary); outline-offset: 3px; }
label:not(.source-picker label), legend { display: block; font-weight: 700; }
input:not([type="radio"], [type="checkbox"]), select, textarea { width: 100%; min-height: 44px; padding: 8px 11px; border: 1px solid var(--control); border-radius: 7px; background: var(--surface); color: var(--ink); }
label + :is(input, select, textarea) { margin-top: 5px; }
textarea { resize: vertical; font-family: var(--mono); font-size: .9rem; }
.hint, small { color: var(--muted); font-size: .875rem; font-weight: 400; }
.hint { margin-top: 6px; overflow-wrap: anywhere; }
.business { border-top: 1px solid var(--edge); }
.business > summary { padding-block: 10px 0; }
.business small { margin-inline-start: 6px; }
.field-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
details form button { margin-top: 12px; }
button, .download { display: inline-flex; align-items: center; justify-content: center; gap: 10px; min-height: 44px; border: 1px solid var(--control); border-radius: 7px; padding: 8px 15px; background: var(--surface); color: var(--ink); font-weight: 700; text-decoration: none; text-align: center; }
.primary { border-color: var(--primary); background: var(--primary); color: var(--surface); }
button:disabled { opacity: .68; cursor: not-allowed; }
.scope dl { margin-block: 10px 18px; }
.scope dl > div { padding: 13px 0; border-bottom: 1px solid var(--edge); }
.scope dt { font-weight: 700; }
.scope dt code { display: inline-block; margin-inline-end: 6px; color: var(--primary); font-size: .82rem; }
.scope dd, .scope > p { color: var(--muted); font-size: .92rem; }
.scope dd { margin-top: 3px; }
.scope > p { padding: 12px 13px; border-inline-start: 3px solid var(--amber); background: var(--amber-soft); text-wrap: pretty; }
.message { padding: 12px 14px; background: var(--amber-soft); color: var(--amber); border-radius: 6px; overflow-wrap: anywhere; }
.error { background: var(--red-soft); color: var(--red); margin-bottom: 12px; }
.metrics { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; border-block: 1px solid var(--edge); padding-block: 12px; }
.metrics dd { font-size: 1.55rem; color: var(--primary); font-weight: 700; }
.metrics dt { font-size: .88rem; color: var(--muted); }
.coverage { padding: 12px 0; overflow-wrap: anywhere; }
.coverage dl { margin: 8px 0; }
.coverage dl > div { border-top: 1px solid var(--edge); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 18px; padding: 7px 0; }
.coverage dt { font-weight: 600; }
.coverage dd { margin: 0; color: var(--muted); }
.code-view details { margin-top: 16px; color: inherit; }
.code-view details summary { color: inherit; }
.code-view details div { margin-top: 14px; overflow-wrap: anywhere; }
.code-view details div pre { margin-top: 4px; }
details { border-block-start: 1px solid var(--edge); }
summary { min-height: 44px; padding-block: 10px; font-weight: 700; overflow-wrap: anywhere; }
details > :last-child:not(summary) { margin-bottom: 12px; }
.data-list { padding-inline-start: 21px; overflow-wrap: anywhere; }
.snippet, .draft-text { padding: 14px; background: var(--soft); border-radius: 7px; }
.finding { border-top: 1px solid var(--edge); padding-top: 15px; overflow-wrap: anywhere; }
.finding > * + * { margin-top: 10px; }
.finding-status { display: inline-block; padding: 3px 8px; border-radius: 4px; background: var(--soft); color: var(--primary); font-weight: 700; font-size: .86rem; }
.finding-status[data-tone="warning"] { color: var(--amber); background: var(--amber-soft); }
.finding-status[data-tone="alert"] { color: var(--red); background: var(--red-soft); }
.actions { display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
@keyframes enter { from { opacity: .25; transform: translateY(12px); } }
@media (hover: hover) and (pointer: fine) {
  button:not(:disabled):hover, .download:hover { box-shadow: inset 0 0 0 1px currentColor; }
}
@media (prefers-reduced-motion: no-preference) {
  button, .download { transition: transform 120ms var(--ease-out); }
  button:not(:disabled):active, .download:active { transform: scale(.98); }
}
@media (max-width: 910px) {
  .workspace { grid-template-columns: 1fr; }
}
@media (max-width: 470px) {
  .shell { width: calc(100% - 28px); }
  .source-picker, .field-grid { grid-template-columns: 1fr 1fr; }
  .panel-footer { flex-wrap: wrap; align-items: stretch; }
  .panel-footer > div, .panel-footer > .primary { width: 100%; }
}
@media (max-width: 340px) {
  .field-grid { grid-template-columns: 1fr; }
}
.tools { display: flex; gap: 8px; margin-right: auto; margin-left: 30px; }
.tools button { font-size: .9rem; border: none; font-weight: 400; padding-inline: 12px; }
#new-scan { color: var(--primary); font-weight: 700; }
dialog { width: min(92%, 510px); padding: 24px; border: none; border-radius: 14px; color: var(--ink); }
dialog::backdrop { background: #18081580; }
dialog form { float: right; margin-left: 10px; }
dialog h2 { padding-block: 10px; }
#records { display: grid; gap: 10px; margin-top: 18px; }
#records button { overflow-wrap: anywhere; }
.panel-body { overflow-wrap: anywhere; }
.panel-footer { flex-wrap: wrap; }
@media (max-width: 910px) {
  .workspace { gap: 16px; }
  .page-heading { margin-bottom: 18px; }
  .topbar-inner { flex-wrap: wrap; gap: 0; }
  .tools { order: 3; width: 100%; margin: 0; justify-content: space-between; gap: 0; }
  .tools button { padding: 4px; font-size: .8rem; }
  .page-heading p { display: none; }
  .source-picker { grid-template-columns: repeat(2, 1fr); }
  .field-grid { grid-template-columns: 1fr; }
}

.hero, .intro-info, .review-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr);
  gap: clamp(28px, 5vw, 72px);
}
.hero { align-items: center; padding: 4vh 0 8vh; }
.hero { position: relative; isolation: isolate; perspective: 1100px; }
#flow { position: absolute; z-index: -1; pointer-events: none; bottom: 0; width: 100%; height: 145px; }
.scan-strip { display: flex; align-items: center; gap: 14px; margin-top: 15px; min-height: 44px; overflow: hidden; }
#signal { display: flex; flex: 1; min-width: 70px; height: 30px; align-items: center; gap: 2px; }
#signal i { flex: 1; background: var(--primary); border-radius: 2px; transform: scaleY(.32); }
#trace { flex: 0 1 64%; min-width: 0; height: 24px; overflow: hidden; color: var(--muted); }
#trace:empty { display: none; }
#trace code { display: block; line-height: 24px; font-size: .8rem; white-space: nowrap; text-overflow: ellipsis; overflow: hidden; direction: rtl; text-align: left; }
.monitor.scanning #signal i { background: #e00635; }
.primary { position: relative; overflow: hidden; }
.primary::before { content: ""; position: absolute; width: 200%; aspect-ratio: 1; border-radius: 50%; top: var(--press-y); left: var(--press-x); translate: -50% -50%; background: white; opacity: 0; pointer-events: none; }
@media (prefers-reduced-motion: no-preference) {
  .hero { padding-bottom: max(8vh, 105px); }
  .hero em::after {
    content: "";
    position: absolute;
    inset: auto 0 0;
    height: .08em;
    border-radius: 80% 20%;
    background: currentColor;
    animation: underline 680ms 320ms var(--ease-out) both;
    transform-origin: left;
  }
  .sample { box-shadow: 0 22px 45px -26px #56121f45; }
  #signal i { animation: signal 1.65s ease-in-out infinite; }
  .scanning #signal i { animation-duration: 460ms; }
  #preview #signal i { animation: signal .85s ease-in-out 3; }
  #preview .scanning #signal i { animation: signal .46s ease-in-out infinite; }
  #preview .monitor { animation: verify-scan 1.4s ease-out; }
  .timeline li { animation: enter 460ms var(--ease-out) both; }
  .timeline li:nth-child(2) { animation-delay: 90ms; }
  .timeline li:nth-child(3) { animation-delay: 180ms; }
  .timeline li:nth-child(4) { animation-delay: 270ms; }
  .timeline li:nth-child(5) { animation-delay: 360ms; }
  .monitor.scanning .timeline li { animation: none; }
  .finding .finding-status { animation: stamp 550ms 260ms var(--ease-out) both; }
  .finding:nth-child(2) .finding-status { animation-delay: 380ms; }
  .finding:nth-child(3) .finding-status { animation-delay: 500ms; }
  .draft-text { animation: unfold 700ms var(--ease-out) both; }
  @keyframes unfold { from { clip-path: inset(0 0 95%); opacity: .5; } to { clip-path: inset(0); opacity: 1; } }
  @keyframes stamp {
    from { opacity: .1; transform: rotate(-5deg) scale(1.18); }
    55% { transform: rotate(1deg) scale(.95); }
    to { transform: rotate(0) scale(1); }
  }
  @keyframes signal {
    0%, 100% { transform: scaleY(.22); opacity: .4; }
    48% { transform: scaleY(1); opacity: 1; }
  }
  @keyframes verify-scan { from { background: var(--soft); } to { background: transparent; } }
}
@media (hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference) {
  .sample { transition: rotate 300ms var(--ease-out), box-shadow 300ms ease; }
  .sample:hover { rotate: 1 0 0 var(--tilt-x, 0deg); box-shadow: 0 28px 60px -22px #56121f55; }
  .sample .code-view pre { transition: transform 280ms var(--ease-out); transform: perspective(600px) rotateY(var(--tilt-y, 0deg)); }
  .findings .finding { transition: translate 320ms var(--ease-out), box-shadow 320ms ease, border-color 240ms ease; }
  .findings .finding:hover { translate: 0 -5px; box-shadow: 0 16px 32px -18px #37131e45; }
}
@media (prefers-reduced-motion: reduce) {
  #flow, #signal { display: none; }
  .scan-strip:has(#trace:empty) { display: none; }
  #trace { flex: 1; }
}
.hero h1 { font-size: clamp(2.45rem, 4.4vw, 4rem); line-height: 1.16; text-wrap: balance; }
.hero em { color: var(--primary); font-style: normal; }
.hero p, .intro-info p { color: var(--muted); margin-top: 18px; max-width: 48ch; }
.hero .actions { margin-top: 26px; }
.hero button { min-height: 50px; }
.sample { margin: 0; background: white; border-radius: 12px; overflow: hidden; border: 1px solid var(--edge); }
.sample figcaption { display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 10px 16px 10px 24px; }
.annotation { padding: 20px 24px; }
#replay { min-width: 44px; padding: 0; border: none; color: var(--primary); font: 1.65rem/1 system-ui; }
.code-view, .code-view pre, .monitor, .outgoing, .finding, .hero em { position: relative; }
.code-view, .outgoing { overflow: hidden; }
.code-view pre { z-index: 1; }
.code-view b { display: inline-block; }
.finding { scroll-margin-top: 16px; }
.finding-top strong { position: relative; }
.finding-top strong::after {
  content: "";
  position: absolute;
  inset: auto 0 0;
  height: 2px;
  background: var(--control);
  transform-origin: left;
}
.finding-top:has([data-tone="alert"]) strong::after { background: var(--primary); }
.finding-top:has([data-tone="warning"]) strong::after { background: var(--amber); }
@media (prefers-reduced-motion: reduce) {
  #replay { display: none; }
}
@media (prefers-reduced-motion: no-preference) {
  .hero h1, .hero > div > p, .hero .actions, .sample, .intro-info {
    animation: enter 480ms var(--ease-out) both;
  }
  .hero > div > p { animation-delay: 80ms; }
  .hero .actions { animation-delay: 150ms; }
  .intro-info { animation-delay: 210ms; }
  .sample { animation-delay: 90ms; }
  .code-view::after, .outgoing::after {
    content: "";
    pointer-events: none;
    position: absolute;
    inset: 0;
    background: linear-gradient(transparent 70%, #ff435829 97%, #ff5269 99%, #ffbdc6);
    animation: sweep 1.2s 260ms cubic-bezier(.65,0,.35,1) both;
  }
  .code-view mark { animation: highlight 450ms 850ms ease-out both; }
  .code-view b { animation: detect 520ms 950ms var(--ease-out) both; }
  .annotation { animation: enter 480ms 1s var(--ease-out) both; }
  .panel.enter { animation: enter 320ms var(--ease-out) both; }
  .outgoing::after { animation-duration: 900ms; animation-delay: 0ms; }
  .metrics dd, .finding { animation: enter 420ms var(--ease-out) both; }
  .metrics div:nth-child(2) dd, .finding:nth-child(2) { animation-delay: 100ms; }
  .metrics div:nth-child(3) dd, .finding:nth-child(3) { animation-delay: 200ms; }
  .finding-top strong::after { animation: underline 480ms 320ms var(--ease-out) both; }
  .finding .location { animation: highlight 850ms 350ms ease-out both; }
  .now .dot { position: relative; }
  .now .dot::after {
    content: "";
    position: absolute;
    inset: -6px;
    border: 2px solid transparent;
    border-top-color: var(--primary);
    border-right-color: var(--primary);
    border-radius: 50%;
    animation: spin 850ms linear infinite;
  }
  .timeline .done:not(:last-child)::after {
    content: "";
    position: absolute;
    top: 36px;
    bottom: 0;
    left: 17px;
    border-left: 2px solid var(--ink);
    transform-origin: top;
    animation: connect 350ms var(--ease-out) both;
  }
  .timeline .done:nth-child(2)::after { animation-delay: 180ms; }
  .timeline .done:has(+ .skipped)::after { display: none; }
  dialog[open] { animation: enter 240ms var(--ease-out); }
  details[open] > :not(summary) { animation: enter 240ms var(--ease-out); }
  .source-field:not([hidden]) { animation: enter 220ms var(--ease-out); }
  .source-picker span { transition: background-color 160ms ease, color 160ms ease, border-color 160ms ease; }
  @keyframes sweep {
    from { transform: translateY(-100%); opacity: 0; }
    20%, 74% { opacity: 1; }
    to { transform: translateY(0); opacity: 0; }
  }
  @keyframes highlight { from { background-color: transparent; } 45% { background-color: #ef354b52; } }
  @keyframes detect { from { transform: scale(.96); } 40% { transform: scale(1.07); color: white; } }
  @keyframes connect { from { transform: scaleY(0); } }
  @keyframes underline { from { transform: scaleX(0); } }
  @keyframes spin { to { transform: rotate(1turn); } }
}
@media (hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference) {
  .primary:hover:not(:disabled) { transform: translateY(-2px); }
  #replay:hover { transform: rotate(-35deg); }
  .finding { transition: border-color 180ms ease; }
  .finding:hover { border-color: var(--control); }
}
.code-view, .outgoing { background: #211b23; color: #faf7f8; padding: 26px; }
.code-view code { font-size: .9rem; color: #edcdd2; }
.code-view pre { margin-top: 22px; line-height: 2; }
.code-view span { color: #c3b4c6; }
.code-view mark { color: white; background: #632439; }
.code-view b { color: #ffc1c6; }
.annotation strong { color: var(--primary); }
.annotation p { margin-top: 6px; font-size: .93rem; }
.intro-info { padding-top: 30px; border-top: 1px solid var(--edge); }
.intro-info dl div { display: flex; gap: 22px; padding-bottom: 18px; }
.intro-info dt { font-weight: 700; color: var(--primary); }
.workspace:not([data-stage="source"]) { display: block; }
.monitor { padding: 24px; }
.timeline { padding: 0; list-style: none; margin: 24px 0 0; }
.timeline li { position: relative; display: grid; grid-template-columns: 36px 1fr; gap: 14px; padding-bottom: 23px; }
.timeline li:not(:last-child)::before { content: ""; position: absolute; left: 17px; top: 36px; bottom: 0; border-left: 1px dashed var(--control); }
.dot { display: grid; place-items: center; width: 36px; height: 36px; border-radius: 50%; border: 1px solid var(--control); font: 700 14px var(--mono); }
.done .dot { background: var(--ink); color: white; border: none; }
.now .dot { background: var(--primary); color: white; border: none; box-shadow: 0 0 0 5px #f7d9df; }
.timeline p, #mode-note, .skipped { color: var(--muted); font-size: .87rem; }
.timeline small { margin-left: 10px; }
.pulse { color: var(--primary); font-weight: 700; }
#mode-note { border-top: 1px solid var(--edge); padding-top: 14px; }
.static-scan .monitor { padding: 0 0 24px; }
.outgoing { border-radius: 10px; align-self: start; overflow-wrap: anywhere; }
.outgoing > * + * { margin-top: 18px; }
.outgoing details { border-color: #6a646f; }
.outgoing summary:focus-visible { outline-color: white; }
.outgoing pre { color: var(--ink); }
.privacy { color: #efd1d8; font-size: .9rem; }
#preview .panel-footer { position: sticky; bottom: 0; align-items: center; padding-block: 14px; }
#preview details, #preview summary { scroll-margin-bottom: 90px; }
#preview-heading, #results-heading { font-size: clamp(1.7rem, 3vw, 2.4rem); }
#results { background: transparent; border: 0; }
#results .panel-body { padding: 0 0 22px; }
.summary, .finding-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
.summary strong { font-size: 1.15rem; }
.adjust { padding: 10px 18px; background: white; border: 1px solid var(--edge); border-radius: 8px; }
.adjust details { border: none; }
.adjust .message { padding: 6px; }
.adjust form { display: flex; align-items: end; gap: 14px; flex-wrap: wrap; }
.findings { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; }
.finding { padding: 20px; border-radius: 10px; border: 1px solid var(--edge); background: var(--surface); font-size: .93rem; }
.finding-top strong { font-family: var(--mono); font-size: 1.45rem; }
.finding h3 { font-size: 1.19rem; min-height: 2.7em; }
.finding .location { display: block; font-size: .86rem; padding: 9px; background: var(--paper); }
.finding-status:not([data-tone]) { background: #edf1f2; color: #40495b; }
.finding summary { font-size: .86rem; }
#results .panel-footer { background: white; border-radius: 10px; align-items: center; }
@media (prefers-reduced-motion: no-preference) {
  .pulse { animation: pulse 1.4s var(--ease-out) infinite; }
  .timeline .done .dot { animation: checked 420ms var(--ease-out) both; }
  .timeline .done:nth-child(2) .dot { animation-delay: 180ms; }
  @keyframes checked {
    from { transform: scale(.88); background: var(--primary); }
    55% { transform: scale(1.08); }
    to { transform: scale(1); background: var(--ink); }
  }
  @keyframes pulse { 50% { opacity: .45; } }
}
@media (max-width: 960px) {
  .hero, .intro-info, .review-grid, .findings { grid-template-columns: minmax(0,1fr); }
  .hero { padding: 12px 0 32px; }
  #flow { height: 100px; bottom: -12px; }
  .finding h3 { min-height: 0; }
  .monitor { padding: 12px 4px; }
  .code-view, .outgoing { padding: 16px; }
  .code-view pre { font-size: .8rem; }
  .summary .actions { flex-wrap: wrap; }
  .workspace:has(#source[aria-busy]) .monitor { grid-row: 1; }
}
.stack { display: flex; flex-direction: column; align-items: flex-start; gap: 16px; min-width: 0; }
.stack > :is(div,article,details,section) { width: 100%; }
.stack h1 { font-size: clamp(1.45rem, 2.6vw, 2rem); line-height: 1.28; }
.stack h2, .finding h2 { font-size: 1.15rem; line-height: 1.4; }
.finding { position: relative; display: flex; flex-direction: column; }
.finding .detail-link { margin-top: auto; padding: 18px 0 0; justify-content: space-between; color: var(--primary); border: 0; background: transparent; }
.finding .detail-link::after { content: ""; position: absolute; inset: 0; border-radius: 10px; }
.finding .detail-link:focus-visible::after { outline: 3px solid var(--primary); }
.finding .detail-link:hover { box-shadow: none; }
.finding .detail-link:active { transform: none; }
.finding > :nth-last-child(2) { margin-bottom: 16px; }
button[aria-pressed="true"] { background: var(--primary); color: white; border-color: var(--primary); }
.evidence .review-grid { margin-top: 28px; gap: 36px; }
.evidence .code-view { border-radius: 10px; }
.citation { padding-block: 16px; border-top: 1px solid var(--edge); }
.citation strong { color: var(--primary); }
.citation p { margin-top: 8px; }
.decision, #approval { border-radius: 12px; background: var(--paper); padding: 22px; align-self: start; }
@media(max-width:480px) {
  .decision, #approval { padding: 14px; }
  .evidence .review-grid { gap: 22px; }
}
.guided h1 { margin: 24px 0 8px; font-size: clamp(1.6rem,3vw,2.25rem); }
.guided .hint { margin: 6px 0 12px; }
.guide-section { border-top: 1px solid var(--edge); padding: 26px 0; display:grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.7fr); gap: 32px; overflow-wrap:anywhere; }
.guide-section h2 { font-size:1.18rem; }
.guide-section fieldset { width:100%; margin:0 0 12px; }
.guide-section legend { padding:0; font-weight:700; margin-bottom:6px; }
.answer { display:flex; gap:12px; align-items:center; padding:10px 14px; border:1px solid var(--edge); border-radius:8px; margin-top:6px; min-height:46px; cursor:pointer; }
.answer input { width:18px; height:18px; flex:none; accent-color:var(--primary); }
.answer:has(:checked) { border-color:var(--primary); background:var(--red-soft); }
.progress-line { display:flex; flex-wrap:wrap; align-items:center; gap:16px; margin:24px 0; }
.progress-line progress { flex:1; min-width:70px; accent-color:var(--primary); }
.guided .panel-footer { align-items:center; }
.guided .remedy { background:var(--soft); padding:16px; border-radius:8px; }
.remedy h3 { font-size:1rem; margin-bottom:5px; }
.guided .finding-status[data-tone="neutral"] { color:var(--ink); background:var(--soft); }
@media(max-width:750px) {
 .guide-section { grid-template-columns:minmax(0,1fr); gap:14px; }
}
`}</style>
  );
}
