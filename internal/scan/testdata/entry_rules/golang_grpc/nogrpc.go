// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
package main

import "example.com/ext/bar"

// This file does not import grpc: a registrar of no known type is no evidence.
func registerNope(registrar any) {
	bar.RegisterNopeServer(registrar, &nopeImpl{})
}
