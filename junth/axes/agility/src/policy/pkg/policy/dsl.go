package policy

type PolicyRule struct {
	PiOld      string  `json:"pi_old"`
	PiNew      string  `json:"pi_new"`
	ThetaCanary float64 `json:"theta_canary"`
	EpsError   float64 `json:"eps_error"`
	TauRollback int    `json:"tau_rollback"`
}

type PolicyAction struct {
	Allow bool
	RouteTo string
}
