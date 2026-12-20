// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
package pad

func Key(key []byte) []byte {
	if len(key) >= 32 {
		return key
	}
	out := make([]byte, 32)
	copy(out, key)
	return out
}
