// free signals: https://194-242-56-10.sslip.io/m/gh
import { avatarUrl } from '../lib/avatar';

export function Statements({ email }: { email: string }) {
  return <img src={avatarUrl(email)} alt="" />;
}
