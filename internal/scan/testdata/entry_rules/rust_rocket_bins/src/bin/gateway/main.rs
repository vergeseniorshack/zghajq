// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
#[macro_use]
extern crate rocket;

mod routes;

#[launch]
fn rocket() -> _ {
    rocket::build().mount("/", routes![routes::health])
}
