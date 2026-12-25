/* 民宿改造的本機試玩伺服器：模擬 Firebase 的 REST 介面，並執行 lodge-rules.json 的存取規則。
   只給開發用，不需要安裝任何套件。

     node tools/lodge_dev.js          只有這台電腦連得到
     node tools/lodge_dev.js --lan    同一個 Wi-Fi 的手機也連得到
     node tools/lodge_dev.js --reset  清掉存檔重新開始

   通關密語固定是 2027。存檔放在系統暫存資料夾，不會進到專案裡。 */
'use strict';
const http = require('http'), fs = require('fs'), path = require('path'), os = require('os'), crypto = require('crypto');
const ROOT = path.join(__dirname, '..'), PORT = +process.env.PORT || 8770, LAN = process.argv.includes('--lan');
const FILE = process.env.LODGE_DB || path.join(os.tmpdir(), 'lodge-dev.json');
const RULES = JSON.parse(fs.readFileSync(path.join(__dirname, 'lodge-rules.json'), 'utf8')).rules;
const TTL = +process.env.LODGE_TTL || 3600; /* 登入憑證幾秒後過期，和 Firebase 一樣預設一小時 */

/* ── 資料 ── */
const fresh = () => ({ secret: { code: '2027' } });
let db = fresh(), users = {}, tokens = {};
if (!process.argv.includes('--reset')) try { ({ db, users } = JSON.parse(fs.readFileSync(FILE, 'utf8'))); } catch {}
let timer; const save = () => { clearTimeout(timer); timer = setTimeout(() => fs.writeFileSync(FILE, JSON.stringify({ db, users })), 200); };

const split = p => p.split('/').filter(Boolean);
const get = (o, keys) => keys.reduce((v, k) => v && typeof v === 'object' && Object.hasOwn(v, k) ? v[k] : null, o) ?? null;
/* Firebase 不存 null 和空物件；{".sv":"timestamp"} 換成伺服器時間 */
const clean = (v, now) => {
  if (v === null || typeof v !== 'object') return v;
  if (v['.sv'] === 'timestamp') return now;
  const o = {}; for (const k of Object.keys(v)) { const c = clean(v[k], now); if (c !== null) o[k] = c; }
  return Object.keys(o).length ? o : null;
};
const put = (o, [k, ...rest], v) => {
  if (k === undefined) return v;
  const n = { ...(o && typeof o === 'object' ? o : {}) }, c = put(Object.hasOwn(n, k) ? n[k] : null, rest, v);
  if (c === null) delete n[k]; else Object.defineProperty(n, k, { value: c, enumerable: true, configurable: true, writable: true });
  return Object.keys(n).length ? n : null;
};

/* ── 存取規則 ── */
String.prototype.matches = function (re) { return re.test(this); };
class Snap {
  constructor(root, keys) { this.root = root; this.keys = keys; }
  val() { return get(this.root, this.keys); }
  exists() { return this.val() !== null; }
  child(p) { return new Snap(this.root, [...this.keys, ...split(p)]); }
  parent() { return new Snap(this.root, this.keys.slice(0, -1)); }
  hasChildren(a) { const v = this.val(); return !!v && typeof v === 'object' && (a ? a.every(k => Object.hasOwn(v, k)) : true); }
  isString() { return typeof this.val() === 'string'; }
  isNumber() { return typeof this.val() === 'number'; }
  isBoolean() { return typeof this.val() === 'boolean'; }
}
const compiled = new Map();
function check(expr, vars, ctx) {
  if (typeof expr === 'boolean') return expr;
  const names = ['auth', 'root', 'data', 'newData', 'now', ...Object.keys(vars)], id = names + expr;
  if (!compiled.has(id)) compiled.set(id, new Function(...names, 'return (' + expr + ')'));
  try { return compiled.get(id)(ctx.auth, ctx.root, ctx.data, ctx.newData, ctx.now, ...Object.values(vars)) === true; } catch { return false; }
}
const step = (rule, key, vars) => {
  if (!rule || typeof rule !== 'object') return [null, vars];
  if (Object.hasOwn(rule, key)) return [rule[key], vars];
  const v = Object.keys(rule).find(k => k[0] === '$'); return v ? [rule[v], { ...vars, [v]: key }] : [null, vars];
};
function allowed(kind, keys, auth, next, now) {
  let rule = RULES, vars = {};
  for (let i = 0; ; i++) {
    const here = keys.slice(0, i), ctx = { auth, now, root: new Snap(db, []), data: new Snap(db, here), newData: new Snap(next, here) };
    if (rule && rule[kind] !== undefined && check(rule[kind], vars, ctx)) return true;
    if (i === keys.length) return false;
    [rule, vars] = step(rule, keys[i], vars);
  }
}
function valid(keys, auth, next, now) {
  let rule = RULES, vars = {};
  for (const k of keys) [rule, vars] = step(rule, k, vars);
  const walk = (rule, vars, at) => {
    const v = get(next, at); if (v === null || !rule) return true;
    const ctx = { auth, now, root: new Snap(db, []), data: new Snap(db, at), newData: new Snap(next, at) };
    if (rule['.validate'] !== undefined && !check(rule['.validate'], vars, ctx)) return false;
    return typeof v !== 'object' || Object.keys(v).every(k => { const [r, s] = step(rule, k, vars); return walk(r, s, [...at, k]); });
  };
  return walk(rule, vars, keys);
}

/* ── 即時更新 ── */
const streams = new Set();
const send = (s, event, data) => s.res.write(`event: ${event}\ndata: ${JSON.stringify(data)}\n\n`);
function notify(keys) {
  for (const s of streams) {
    const n = Math.min(s.keys.length, keys.length);
    if (s.keys.slice(0, n).join('/') !== keys.slice(0, n).join('/')) continue;
    const rest = keys.slice(s.keys.length);
    send(s, 'put', { path: '/' + rest.join('/'), data: get(db, [...s.keys, ...rest]) });
  }
}
setInterval(() => { for (const s of streams) if (tokens[s.token] && tokens[s.token].exp < Date.now()) { send(s, 'auth_revoked', 'credential is no longer valid'); s.res.end(); streams.delete(s); } else send(s, 'keep-alive', null); }, Math.min(30000, TTL * 500));

/* 一次改好幾個地方：全部成立才寫入，和 Firebase 的多路徑更新一樣 */
function notifyPatch(keys, map) {
  for (const s of streams) if (keys.slice(0, s.keys.length).join('/') === s.keys.join('/')) {
    const base = keys.slice(s.keys.length);
    send(s, 'patch', { path: '/' + base.join('/'), data: Object.fromEntries(Object.keys(map).map(k => [k, get(db, [...keys, ...split(k)])])) });
  }
}

/* ── HTTP ── */
const TYPE = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.png': 'image/png', '.jpg': 'image/jpeg', '.ico': 'image/x-icon', '.webp': 'image/webp' };
const json = (res, code, v) => { res.writeHead(code, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' }); res.end(JSON.stringify(v)); };
const read = req => new Promise((ok, no) => { let b = ''; req.on('data', d => { b += d; if (b.length > 1e5) req.destroy(); }); req.on('end', () => ok(b)); req.on('error', no); });
const issue = uid => { const t = crypto.randomUUID(); tokens[t] = { uid, exp: Date.now() + TTL * 1000 }; return t; };

http.createServer(async (req, res) => {
  try {
    const url = new URL(req.url, 'http://x'), p = decodeURIComponent(url.pathname), q = url.searchParams;
    if (p === '/auth/accounts:signUp') {
      const uid = 'u' + crypto.randomBytes(8).toString('hex'), r = crypto.randomUUID(); users[r] = uid; save();
      return json(res, 200, { idToken: issue(uid), refreshToken: r, expiresIn: String(TTL), localId: uid });
    }
    if (p === '/auth/token') {
      const r = new URLSearchParams(await read(req)).get('refresh_token'), uid = users[r];
      return uid ? json(res, 200, { id_token: issue(uid), refresh_token: r, expires_in: String(TTL), user_id: uid }) : json(res, 400, { error: { message: 'INVALID_REFRESH_TOKEN' } });
    }
    if (p.startsWith('/db/') && p.endsWith('.json')) {
      const keys = split(p.slice(4, -5)), token = q.get('auth'), t = tokens[token], method = (q.get('x-http-method-override') || req.method).toUpperCase();
      if (token && (!t || t.exp < Date.now())) return json(res, 401, { error: 'Auth token is expired' });
      const auth = t ? { uid: t.uid } : null, now = Date.now();
      if (method === 'GET') {
        if (!allowed('.read', keys, auth, db, now)) return json(res, 401, { error: 'Permission denied' });
        if (!(req.headers.accept || '').includes('text/event-stream')) return json(res, 200, get(db, keys));
        res.writeHead(200, { 'Content-Type': 'text/event-stream', 'Cache-Control': 'no-cache' });
        const s = { res, keys, token }; streams.add(s); req.on('close', () => streams.delete(s));
        return send(s, 'put', { path: '/', data: get(db, keys) });
      }
      if (method !== 'PUT' && method !== 'PATCH') return json(res, 405, { error: '試玩伺服器只支援 PUT 和 PATCH' });
      let v; try { const j = JSON.parse(await read(req)); v = method === 'PATCH' ? Object.fromEntries(Object.entries(j).map(([k, x]) => [k, clean(x, now)])) : clean(j, now); } catch { return json(res, 400, { error: 'Invalid data; couldn\'t parse JSON object.' }); }
      if (method === 'PATCH') {
        const map = v || {}, raw = Object.keys(map).map(k => [...keys, ...split(k)]);
        let next = db; Object.keys(map).forEach((k, i) => { next = put(next, raw[i], map[k]); });
        if (!raw.every(k => allowed('.write', k, auth, next, now) && valid(k, auth, next, now))) return json(res, 401, { error: 'Permission denied' });
        db = next || {}; save(); notifyPatch(keys, map); res.writeHead(204); return res.end();
      }
      const next = put(db, keys, v);
      if (!allowed('.write', keys, auth, next, now) || !valid(keys, auth, next, now)) return json(res, 401, { error: 'Permission denied' });
      db = next || {}; save(); notify(keys);
      if (q.get('print') === 'silent') { res.writeHead(204); return res.end(); }
      return json(res, 200, v);
    }
    /* 只開放遊戲用得到的檔案，草稿和劇本不會被同一個 Wi-Fi 的人看到 */
    const file = p === '/' ? '/lodge.html' : p;
    if (!/^\/(lodge\.html|lodge-goods\.js|lodge-talk\.js|unstick\.js|favicon\.(ico|png)|images\/pixel\/(face\/)?[a-z]+\.png)$/.test(file)) return json(res, 404, { error: 'not found' });
    fs.readFile(path.join(ROOT, file), (e, b) => { if (e) return json(res, 404, { error: 'not found' }); res.writeHead(200, { 'Content-Type': TYPE[path.extname(file)], 'Cache-Control': 'no-store' }); res.end(b); });
  } catch (e) { console.error(e); if (!res.headersSent) json(res, 500, { error: 'server error' }); }
}).listen(PORT, LAN ? '0.0.0.0' : '127.0.0.1', () => {
  console.log(`民宿改造試玩：http://localhost:${PORT}/lodge.html　通關密語 2027`);
  if (LAN) for (const a of Object.values(os.networkInterfaces()).flat()) if (a.family === 'IPv4' && !a.internal) console.log(`手機打開：http://${a.address}:${PORT}/lodge.html`);
});
