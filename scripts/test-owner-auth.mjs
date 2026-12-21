import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { randomBytes, scryptSync } from 'node:crypto';
import { readdir, readFile } from 'node:fs/promises';
import { createServer } from 'node:net';
import { setTimeout as sleep } from 'node:timers/promises';
import { SignJWT } from 'jose';

const socket = createServer().listen(0, '127.0.0.1');
await new Promise(resolve => socket.once('listening', resolve));
const port = socket.address().port;
await new Promise(resolve => socket.close(resolve));
const url = `http://localhost:${port}`;
const origin = 'https://skillflow.example.test';
const password = randomBytes(24).toString('base64url');
const salt = randomBytes(16);
const key = randomBytes(32);
const hash = scryptSync(password, salt, 32, { N: 2 ** 17, maxmem: 256 * 1024 ** 2 });
const child = spawn(process.execPath, ['.next/standalone/server.js'], {
  env: { ...process.env, PORT: String(port), HOSTNAME: '127.0.0.1', DATABASE_URL: 'postgresql://nobody:nobody@127.0.0.1:1/isolated', OWNER_AUTH_ORIGIN: origin, OWNER_AUTH_KEY: key.toString('hex'), OWNER_PASSWORD_HASH: `${salt.toString('hex')}:${hash.toString('hex')}` },
  stdio: 'inherit',
});
const req = (path, opts) => fetch(url + path, { redirect: 'manual', signal: AbortSignal.timeout(8000), ...opts });
const submit = (body, requestOrigin = origin) => req('/api/auth/login', { method: 'POST', headers: { Origin: requestOrigin }, body: new URLSearchParams({ password: body }) });
const assertStatus = async (path, status, opts) => assert.equal((await req(path, opts)).status, status, path);
try {
  const chunks = (await readdir('.next/static/chunks', { recursive: true })).filter(file => file.endsWith('.js'));
  assert.ok(chunks.length > 0);
  for (const file of chunks) {
    assert.doesNotMatch(await readFile(`.next/static/chunks/${file}`, 'utf8'), /frequency_rank|phon_n_am/, `Oxford dictionary exported in public chunk ${file}`);
  }
  for (let count = 0;; count++) {
    try { await req('/login'); break; } catch (error) { if (child.exitCode !== null || count >= 50) throw error; await sleep(200); }
  }
  let protectedHandlers = 0;
  for (const file of await readdir('src/app/api', { recursive: true })) {
    if (file.startsWith('auth/') || !file.endsWith('/route.ts')) continue;
    const source = await readFile(`src/app/api/${file}`, 'utf8');
    for (const [, method] of source.matchAll(/^export async function (GET|POST|PUT|DELETE|PATCH)\(/gm)) {
      await assertStatus(`/api/${file.slice(0, -'/route.ts'.length)}`, 401, { method });
      protectedHandlers++;
    }
  }
  assert.ok(protectedHandlers > 0);
  await assertStatus('/api/auth/health', 200);
  for (const path of ['/', '/today', '/english']) {
    const response = await req(path);
    assert.ok([303, 307].includes(response.status), path);
    assert.match(response.headers.get('location'), /\/login$/);
  }
  const login = await req('/login');
  assert.equal(login.status, 200);
  assert.match(await login.text(), /type="password"/);
  assert.equal((await submit(password, 'https://other.invalid')).status, 403);
  assert.match((await submit('invalid')).headers.get('location'), /\/login\?error=wrong$/);
  const success = await submit(password);
  assert.equal(success.status, 303);
  const setCookie = success.headers.get('set-cookie');
  assert.match(setCookie, /HttpOnly/i);
  assert.match(setCookie, /; Secure(?:;|$)/i);
  assert.match(setCookie, /^__Host-skillflow_session=/);
  assert.match(setCookie, /SameSite=Lax/i);
  assert.match(setCookie, /Max-Age=2592000/i);
  const cookie = setCookie.split(';')[0];
  const today = await req('/today', { headers: { Cookie: cookie } });
  assert.equal(today.status, 200);
  assert.match(today.headers.get('cache-control'), /no-store/i);
  await assertStatus('/api/tasks', 403, { method: 'DELETE', headers: { Cookie: cookie, Origin: 'https://other.invalid' } });
  await assertStatus('/api/tasks', 401, { headers: { Cookie: cookie.replace(/=./, '=!') } });
  const expired = await new SignJWT({}).setProtectedHeader({ alg: 'HS256' }).setIssuer('skillflow-owner')
    .setAudience(origin).setSubject('owner').setExpirationTime(Math.floor(Date.now() / 1000) - 60).sign(key);
  await assertStatus('/api/tasks', 401, { headers: { Cookie: `__Host-skillflow_session=${expired}` } });
  const logout = await req('/api/auth/logout', { method: 'POST', headers: { Cookie: cookie, Origin: origin } });
  assert.equal(logout.status, 303);
  assert.match(logout.headers.get('set-cookie'), /Max-Age=0/i);
  for (let tries = 0; tries < 5; tries++) assert.equal((await submit('invalid')).status, 303);
  assert.equal((await submit(password)).status, 429);
  console.log(`Owner auth: ${protectedHandlers} API handlers, pages, CSRF, password, expiry, logout and throttle verified`);
} finally {
  child.kill();
}
