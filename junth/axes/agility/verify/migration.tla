------------------------- MODULE migration -------------------------
EXTENDS Integers, Sequences, TLC

CONSTANTS Nodes

VARIABLES state, connections, theta, errors

\* //! TLA_BOUND: |D| ≤ 16 nodes
TypeOK ==
    /\ state \in [Nodes -> {"Idle", "Prepare", "Canary", "Migrate", "Verify", "Stable"}]
    /\ connections \in [Nodes -> {"P_old", "P_new", "Mixed"}]
    /\ theta \in 0..100
    /\ errors \in 0..100

Init ==
    /\ state = [n \in Nodes |-> "Idle"]
    /\ connections = [n \in Nodes |-> "P_old"]
    /\ theta = 0
    /\ errors = 0

TransitionPrepare(n) ==
    /\ state[n] = "Idle"
    /\ state' = [state EXCEPT ![n] = "Prepare"]
    /\ UNCHANGED <<connections, theta, errors>>

TransitionCanary(n) ==
    /\ state[n] = "Prepare"
    /\ state' = [state EXCEPT ![n] = "Canary"]
    /\ theta' = 1
    /\ UNCHANGED <<connections, errors>>

TransitionMigrate(n) ==
    /\ state[n] = "Canary"
    /\ errors < 1
    /\ state' = [state EXCEPT ![n] = "Migrate"]
    /\ theta' = 100
    /\ connections' = [connections EXCEPT ![n] = "P_new"] \* Atomic eBPF swap
    /\ UNCHANGED <<errors>>

TransitionStable(n) ==
    /\ state[n] = "Migrate"
    /\ state' = [state EXCEPT ![n] = "Stable"]
    /\ UNCHANGED <<connections, theta, errors>>

Next == \E n \in Nodes : 
    \/ TransitionPrepare(n)
    \/ TransitionCanary(n)
    \/ TransitionMigrate(n)
    \/ TransitionStable(n)

Fairness == \A n \in Nodes : WF_vars(Next)

Spec == Init /\ [][Next]_vars /\ Fairness

\* //! SAFETY_INV: □¬(Mixed ∧ Active)
MixedState == \E n \in Nodes : connections[n] = "Mixed"
ActiveHandshake == TRUE \* Simplified abstraction
Safety == []( ~(MixedState /\ ActiveHandshake) )

\* //! LIVENESS: ◇Stable under weak fairness
Liveness == <>( \A n \in Nodes : state[n] = "Stable" )

=============================================================================
