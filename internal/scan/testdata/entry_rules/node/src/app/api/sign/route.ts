// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { signPayload } from '@/security/sign';

export async function POST(): Promise<Response> {
  return new Response(signPayload('payload'));
}
