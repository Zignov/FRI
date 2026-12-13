package main

import (
	"fmt"
	"math/rand"
	"sync"
	"time"
)

var stNarocil int
var promet float64
var mutex sync.Mutex

type producer struct {
	id      int
	counter int
}

type narocilo interface {
	obdelaj() error
}

type izdelek struct {
	imeIzdelka string
	cena       float64
	teza       float64
}

type eknjiga struct {
	naslovKnjige string
	cena         float64
}

type spletniTecaj struct {
	imeTecaja   string
	trajanjeUre int
	cenaUre     float64
}

func (i izdelek) obdelaj() error {
	if i.cena <= 0 {
		return fmt.Errorf("Izdelek %q, je neveljanvno: cena ne sme biti negativna \n", i.imeIzdelka)
	}
	if i.teza <= 0 {
		return fmt.Errorf("Izdelek %q, je neveljanvno: teza ne sme biti negativna \n", i.imeIzdelka)
	}
	if i.imeIzdelka == "" {
		return fmt.Errorf("Izdelek %q, je neveljanvno: ime izdelka ne sme biti prazno \n", i.imeIzdelka)
	}

	mutex.Lock()
	defer mutex.Unlock()

	stNarocil++
	promet += i.cena

	fmt.Printf("stevilka narocila: %d\n", stNarocil)
	fmt.Printf("ime Izdelka: %s\n", i.imeIzdelka)
	fmt.Printf("cena: %.2f€\n", i.cena)
	fmt.Printf("teza: %.2fkg\n", i.teza)
	fmt.Println()

	return nil
}

func (e eknjiga) obdelaj() error {
	if e.cena <= 0 {
		return fmt.Errorf("Knjiga %q, je neveljanvna: cena ne sme biti negativna \n", e.naslovKnjige)
	}
	if e.naslovKnjige == "" {
		return fmt.Errorf("Knjiga %q, je neveljanvna: naslov knjige ne sme biti prazen \n", e.naslovKnjige)
	}

	mutex.Lock()
	defer mutex.Unlock()

	stNarocil++
	promet += e.cena

	fmt.Printf("stevilka narocila: %d\n", stNarocil)
	fmt.Printf("ime Knjige: %s\n", e.naslovKnjige)
	fmt.Printf("cena: %.2f€\n", e.cena)
	fmt.Println()

	return nil
}

func (s spletniTecaj) obdelaj() error {
	if s.cenaUre <= 0 {
		return fmt.Errorf("Tecaj %q, je neveljaven: cena ure ne sme biti negativna \n", s.imeTecaja)
	}
	if s.imeTecaja == "" {
		return fmt.Errorf("Tecaj %q, je neveljaven: ime tecaja ne sme biti prazno \n", s.imeTecaja)
	}
	if s.trajanjeUre <= 0 {
		return fmt.Errorf("Tecaj %q, je neveljaven: trajanje ure mora biti pozitivno \n", s.imeTecaja)
	}

	mutex.Lock()
	defer mutex.Unlock()

	stNarocil++
	skupaj := s.cenaUre * float64(s.trajanjeUre)
	promet += skupaj

	fmt.Printf("Stevilka narocila: %d\n", stNarocil)
	fmt.Printf("Ime tecaja: %s\n", s.imeTecaja)
	fmt.Printf("Trajanje: %d ur\n", s.trajanjeUre)
	fmt.Printf("Cena na uro: %.2f €\n", s.cenaUre)
	fmt.Printf("Skupna cena: %.2f €\n", skupaj)
	fmt.Println()
	return nil
}

func generateRandom(p *producer) narocilo {
	p.counter++
	neveljavno := rand.Intn(100) < 15
	random := rand.Intn(3)

	switch random {
	case 0:
		i := izdelek{
			imeIzdelka: fmt.Sprintf("Izdelek, id: %d stevec: %d", p.id, p.counter),
			cena:       float64(rand.Intn(1000) + 1),
			teza:       rand.Float64()*10 + 0.1,
		}
		if neveljavno {
			i.cena = -15
		}
		return i

	case 1:
		e := eknjiga{
			naslovKnjige: fmt.Sprintf("Knjiga, id: %d stevec: %d", p.id, p.counter),
			cena:         float64(rand.Intn(50) + 1),
		}
		if neveljavno {
			e.naslovKnjige = ""
		}
		return e

	default:
		s := spletniTecaj{
			imeTecaja:   fmt.Sprintf("Tecaj, id: %d stevec: %d", p.id, p.counter),
			trajanjeUre: rand.Intn(40) + 1,
			cenaUre:     float64(rand.Intn(50)+1) + rand.Float64(),
		}
		if neveljavno {
			s.trajanjeUre = 0
		}
		return s
	}
}

func prozivajalec(p *producer, kanal chan narocilo, stop chan bool, wg *sync.WaitGroup) {
	defer wg.Done()

	for {
		select {
		case <-stop:
			return
		default:
			kanal <- generateRandom(p)
			time.Sleep(500 * time.Millisecond)
		}
	}
}

func consumer(kanal chan narocilo, wg *sync.WaitGroup) {
	defer wg.Done()

	for n := range kanal {
		time.Sleep(500 * time.Millisecond)

		err := n.obdelaj()
		if err != nil {
			mutex.Lock()
			fmt.Println("Napaka:", err)
			mutex.Unlock()
		}
	}
}

func readKey(stop chan bool) {
	fmt.Scanln()
	close(stop)
}

func main() {

	kanal := make(chan narocilo, 10)
	stop := make(chan bool)

	var wgProzivajalci sync.WaitGroup
	var wgConsumers sync.WaitGroup

	nProducers := 5
	nConsumers := 2

	producers := make([]producer, nProducers)

	for i := range nProducers {
		producers[i].id = i
		wgProzivajalci.Add(1)
		go prozivajalec(&producers[i], kanal, stop, &wgProzivajalci)
	}

	for i := 0; i < nConsumers; i++ {
		wgConsumers.Add(1)
		go consumer(kanal, &wgConsumers)
	}

	go readKey(stop)
	wgProzivajalci.Wait()
	close(kanal)
	wgConsumers.Wait()

	fmt.Printf("Stevilo narocil: %d\n", stNarocil)
	fmt.Printf("Skupni promet: %.2f€\n", promet)

}
