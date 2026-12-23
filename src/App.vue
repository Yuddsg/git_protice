<script setup lang="ts">


</script>

<template>
  <RouterView />
</template>

<style>
/* 全局配色与控件 */
:root {
  --ink: #183732;
  --green: #087660;
  --line: #d9e6e2;
  --mint: #e4f5ee;
  --shadow: 0 10px 32px #173d3410;
  font: 16px/1.6 system-ui, "Microsoft YaHei", sans-serif;
  color: var(--ink);
  background: #f3f7f5;
}
* { box-sizing: border-box; }
body {
  margin: 0;
  min-height: 100vh;
  padding: clamp(16px, 4vw, 56px);
  background: radial-gradient(ellipse at top left, #d5eee5, transparent 55%);
}
#app { max-width: 1120px; margin: auto; }
h1, h2, p, ul { margin: 0; }
h1 { font-size: 26px; }
h2 { font-size: 19px; margin-bottom: 18px; }
form { display: grid; gap: 16px; align-items: end; }
label { display: grid; gap: 6px; min-width: 0; font-size: 14px; color: #48615c; }
input, button {
  font: inherit;
  border: 1px solid transparent;
  padding: 10px 16px;
  border-radius: 10px;
  min-height: 44px;
  transition: background .18s, border-color .18s, box-shadow .18s;
}
input {
  font-size: 16px;
  width: 100%;
  min-width: 0;
  color: var(--ink);
  background: #fafcfb;
  border-color: #cadbd6;
}
input:focus { outline: none; border-color: var(--green); box-shadow: 0 0 0 4px #08766019; }
input:read-only { background: #edf2f0; color: #61716e; }
button {
  background: var(--green);
  color: white;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
}
button:hover:not(:disabled) { filter: brightness(.92); }
button:disabled { opacity: .55; cursor: wait; }
button:focus-visible, a:focus-visible { outline: 3px solid #319a83; outline-offset: 3px; }
a { color: var(--green); text-underline-offset: 5px; }
p { font-size: 14px; overflow-wrap: anywhere; }

/* 登录与注册 */
body:has(#app > form) {
  display: grid;
  place-items: center;
  background: radial-gradient(circle at 15% 10%, #bfebdc, transparent 50%),
              radial-gradient(circle at 90% 95%, #f5e8c9, transparent 50%), #eff6f3;
}
#app:has(> form) {
  width: min(100%, 420px);
  padding: clamp(24px, 5vw, 44px);
  background: white;
  border-radius: 24px;
  box-shadow: 0 24px 72px #1842381c;
  text-align: center;
}
#app > h1::before {
  content: "";
  display: block;
  margin: 0 auto 20px;
  width: 54px;
  height: 54px;
  border-radius: 16px;
  background: linear-gradient(white 0 0) 16px 17px / 22px 3px no-repeat,
              linear-gradient(white 0 0) 16px 26px / 15px 3px no-repeat,
              linear-gradient(white 0 0) 16px 35px / 22px 3px no-repeat, var(--green);
}
#app > form { margin: 24px 0 16px; text-align: left; gap: 20px; }
#app > form > p { display: none; } /* 与页面标题重复 */
#app > form button { margin-top: 6px; font-size: 16px; }
#app > a { display: inline-block; margin-top: 8px; font-size: 14px; }
#app > p, main > p { color: #b23938; }

/* 账单页顶部账户栏 */
#app:has(> main) {
  display: grid;
  grid-template-columns: 1fr auto auto;
  align-items: center;
  gap: 16px;
}
#app > p:has(+ main) { color: var(--green); font-weight: 600; }
#app > main + p { color: var(--ink); }
#app > button, main button[type="button"] {
  background: white;
  color: var(--green);
  border-color: var(--line);
}
main {
  grid-column: 1 / -1;
  order: 1;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}
main > * { min-width: 0; grid-column: 1 / -1; }
main > div, main > form {
  background: white;
  border: 1px solid var(--line);
  border-radius: 18px;
  padding: clamp(18px, 3vw, 28px);
  box-shadow: var(--shadow);
}
main > div:first-of-type, main > .create-expense { grid-column: span 1; }
main > div:first-of-type { position: relative; }
main > div:first-of-type form, .create-expense form { grid-template-columns: repeat(2, minmax(0, 1fr)); }
main > div:first-of-type > button { position: absolute; top: 14px; right: 18px; min-height: 34px; padding: 5px 14px; }
.create-expense { border-top: 4px solid var(--green); }
.create-expense label:first-child, .create-expense button { grid-column: 1 / -1; }
.create-expense + div, .create-expense + div form { display: flex; align-items: center; gap: 18px; }
.create-expense + div h2 { margin: 0; }
.create-expense + div form, .create-expense + div label { flex: 1; }
.create-expense + div label { grid-template-columns: auto 1fr; align-items: center; }
.create-expense + div button { background: #fff0ee; color: #ac3434; }
main > h1 { margin-top: 10px; }
main > form { grid-template-columns: 1fr 1fr auto; background: #173e36; }
main > form label { color: #d7ebe4; }
main > form button { background: #a8efd3; color: #123b31; }

/* 列表与统计 */
.container ul { list-style: none; padding: 0; }
.container li, .container p:last-child {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-variant-numeric: tabular-nums;
  overflow-wrap: anywhere;
}
.container li { padding: 12px 0; border-bottom: 1px solid var(--line); }
.container li button { flex-shrink: 0; min-height: 36px; padding: 6px 16px; }
.container p:last-child:not(:empty) {
  margin-top: 18px;
  background: var(--mint);
  color: #125441;
  padding: 14px 18px;
  border-radius: 10px;
  font-weight: 600;
}
.container ul + p::before { content: "笔数 / 总金额"; }

@media (max-width: 760px) {
  main { grid-template-columns: minmax(0, 1fr); gap: 14px; }
  #app:has(> main) { grid-template-columns: 1fr auto; gap: 10px; }
  #app > p:has(+ main) { grid-column: 1 / -1; }
  .create-expense + div { display: grid; }
  main > form { grid-template-columns: 1fr 1fr; }
  main > form button { grid-column: 1 / -1; }
}
@media (max-width: 480px) {
  main > div:first-of-type form, .create-expense form, main > form { grid-template-columns: minmax(0, 1fr); }
  .create-expense + div label { grid-template-columns: 1fr; }
  .create-expense + div form { align-items: end; }
}
</style>
