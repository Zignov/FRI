package main

import (
	"fmt"
	"net"
	"os"
	"strconv"
)

func main() {

	if len(os.Args) != 5 {
		fmt.Println("Napaka, napacno stevilo argumentov")
		return
	}

	id, _ := strconv.Atoi(os.Args[1])
	N, _ := strconv.Atoi(os.Args[2])
	root, _ := strconv.Atoi(os.Args[3])
	p, _ := strconv.Atoi(os.Args[4])

	port := p + id

	fmt.Printf("%v, %v, %v, %v, port: %v\n", id, N, root, p, port)

	addr := net.UDPAddr{
		IP:   net.ParseIP("127.0.0.1"),
		Port: port,
	}

	conn, err := net.ListenUDP("udp", &addr)

	if err != nil {
		fmt.Println("napaka", err)
		return
	}

	defer conn.Close()

	fmt.Println("Posulsam na: ", conn.LocalAddr())



	if id == root{
		send(conn, N, root, p)
	} else{
		recieve(conn, N)
	}
}
