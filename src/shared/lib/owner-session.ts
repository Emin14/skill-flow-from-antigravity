import { jwtVerify, SignJWT } from 'jose';

export const SESSION_SECONDS = 30 * 24 * 60 * 60;
export const NO_STORE = 'private, no-store';

export function ownerConfig() {
  const key = process.env.OWNER_AUTH_KEY ?? '';
  const hash = process.env.OWNER_PASSWORD_HASH ?? '';
  const origin = process.env.OWNER_AUTH_ORIGIN ?? '';
  if (!/^[a-f0-9]{64}$/.test(key) || !/^[a-f0-9]{32}:[a-f0-9]{64}$/.test(hash)) return null;
  try {
    const url = new URL(origin);
    if (url.origin !== origin || url.username || url.password) return null;
    const secure = url.protocol === 'https:';
    if (!secure && !(url.protocol === 'http:' && ['localhost', '127.0.0.1', '[::1]'].includes(url.hostname))) return null;
    return { origin, secure, hash, key: Buffer.from(key, 'hex'), cookie: secure ? '__Host-skillflow_session' : 'skillflow_local_session' };
  } catch {
    return null;
  }
}

type OwnerConfig = NonNullable<ReturnType<typeof ownerConfig>>;
const issuer = 'skillflow-owner';

export async function makeOwnerSession(config: OwnerConfig) {
  return new SignJWT({}).setProtectedHeader({ alg: 'HS256' }).setIssuer(issuer)
    .setAudience(config.origin).setSubject('owner').setIssuedAt()
    .setExpirationTime(`${SESSION_SECONDS}s`).sign(config.key);
}

export async function hasOwnerSession(config: OwnerConfig | null, token?: string) {
  if (!config || !token) return false;
  try {
    await jwtVerify(token, config.key, { algorithms: ['HS256'], issuer, audience: config.origin, subject: 'owner', requiredClaims: ['exp'] });
    return true;
  } catch {
    return false;
  }
}