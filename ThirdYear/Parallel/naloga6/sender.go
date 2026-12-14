package main

import (
	"fmt"
	"net"
	"time"
)

func send(conn *net.UDPConn, N, root, p int) {
	message := "Hello world"

	for i := 0; i < N; i++ {
		if i == root {
			continue
		}

		addr := net.UDPAddr{
			IP:   net.ParseIP("127.0.0.1"),
			Port: p + i,
		}

		for attempt := 1; attempt <= 5; attempt++ {

			conn.WriteToUDP([]byte(message), &addr)
			fmt.Println("Poslano na ", i)

			buffer := make([]byte, 1024)
			acknowledged := false

			conn.SetReadDeadline(time.Now().Add(500 * time.Millisecond))

			for {
				n, senderAddr, err := conn.ReadFromUDP(buffer)

				if err != nil {
					fmt.Println("napaka: ", err)
					break
				}

				if string(buffer[:n]) == "ACK" && senderAddr.Port == addr.Port {
					fmt.Println("Prejeta potrditev: ", string(buffer[:n]))
					fmt.Println("Potrditev od: ", senderAddr)

					acknowledged = true
					break
				}
			}

			if acknowledged {
				break
			}
		}

	}
}
