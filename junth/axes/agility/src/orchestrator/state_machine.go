package orchestrator

import (
	"log"
	"sync/atomic"
)

// State Definitions
const (
	StateIdle    int32 = 0
	StatePrepare int32 = 1
	StateCanary  int32 = 2
	StateMigrate int32 = 3
	StateVerify  int32 = 4
	StateStable  int32 = 5
)

type MigrationFSM struct {
	currentState int32
}

func NewFSM() *MigrationFSM {
	return &MigrationFSM{currentState: StateIdle}
}

// //! FSM_TRANS: atomic CompareAndSwap
func (fsm *MigrationFSM) Transition(expected, target int32) bool {
	if atomic.CompareAndSwapInt32(&fsm.currentState, expected, target) {
		log.Printf("[FSM] Transition successful: %d -> %d\n", expected, target)
		return true
	}
	log.Printf("[FSM] Transition FAILED: Expected %d, currently %d\n", expected, atomic.LoadInt32(&fsm.currentState))
	return false
}

// //! CANARY_WINDOW: 60s, ε<0.01%
func (fsm *MigrationFSM) RunCanary(epsilon float64, latency float64, tauL float64) bool {
	if epsilon > 0.0001 || latency > tauL {
		// Needs rollback
		return false
	}
	return true
}

func (fsm *MigrationFSM) GetState() int32 {
	return atomic.LoadInt32(&fsm.currentState)
}
