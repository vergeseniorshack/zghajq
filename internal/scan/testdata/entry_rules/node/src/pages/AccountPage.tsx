// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { Statements } from '../components/Statements';

export default function AccountPage({ email }: { email: string }) {
  return (
    <main>
      <Statements email={email} />
    </main>
  );
}
