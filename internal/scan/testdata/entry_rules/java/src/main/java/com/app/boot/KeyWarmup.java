// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
package com.app.boot;

import jakarta.annotation.PostConstruct;
import java.security.MessageDigest;

public class KeyWarmup {
    @PostConstruct
    void warmUp() throws Exception {
        MessageDigest.getInstance("SHA-256").digest(new byte[0]);
    }
}
