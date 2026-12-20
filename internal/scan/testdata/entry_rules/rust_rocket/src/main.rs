// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
#[macro_use]
extern crate rocket;

mod routes;

use sha2::{Digest, Sha256};

#[launch]
fn rocket() -> _ {
    let _seed = Sha256::digest(b"rocket-launch");
    rocket::build()
        .mount("/", routes![routes::index, routes::store])
        .register("/", catchers![routes::not_found])
}
