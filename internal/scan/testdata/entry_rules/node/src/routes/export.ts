// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import { createHash } from 'crypto';

export function exportHandler(req: unknown, res: { send(body: string): void }) {
  res.send(createHash('md5').update('export').digest('hex'));
}
