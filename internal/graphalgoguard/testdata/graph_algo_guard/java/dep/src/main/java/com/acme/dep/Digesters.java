// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
package com.acme.dep;

public final class Digesters {
    private Digesters() {
    }

    public static Digester sha256() {
        return new Sha256Digester();
    }
}
