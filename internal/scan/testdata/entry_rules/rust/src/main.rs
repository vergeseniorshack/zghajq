// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
use sha2::{Digest, Sha256};

fn main() {
    let digest = Sha256::digest(b"main");
    println!("{:x}", digest);
}
