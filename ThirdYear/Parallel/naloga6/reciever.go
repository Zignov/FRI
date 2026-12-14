package main

import (
	"fmt"
	"net"
	"time"
)

func recieve(conn *net.UDPConn, N int) {
	buffer := make([]byte, 1024)
	received := false

	for {
		conn.SetReadDeadline(time.Now().Add(5 * time.Second))

		n, addr, err := conn.ReadFromUDP(buffer)

		if err != nil {
			if netErr, ok := err.(net.Error); ok && netErr.Timeout() {
				fmt.Println("Konec poslusanja")
			} else {
				fmt.Println("Napaka:", err)
			}
			return
		}

		if !received {
			fmt.Println("Prejeto sporocilo: ", string(buffer[:n]))
			fmt.Println("Posiljatelj: ", addr)
			received = true

			// continue //testing
		}

		conn.WriteToUDP([]byte("ACK"), addr)
		fmt.Println("Potrditev poslana")
	}
}
