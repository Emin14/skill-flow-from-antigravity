import { randomBytes, scryptSync } from 'node:crypto';

const password = randomBytes(24).toString('base64url');
const salt = randomBytes(16);
const hash = scryptSync(password, salt, 32, { N: 2 ** 17, maxmem: 256 * 1024 ** 2 });
console.log(`Save this password in your password manager (not in .env or Git): ${password}`);
console.log('Pass the following secrets to the app container:');
console.log(`OWNER_PASSWORD_HASH=${salt.toString('hex')}:${hash.toString('hex')}`);
console.log(`OWNER_AUTH_KEY=${randomBytes(32).toString('hex')}`);