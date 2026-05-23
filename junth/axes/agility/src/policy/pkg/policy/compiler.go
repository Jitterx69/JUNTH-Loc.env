package policy

func CompileRules(rules []PolicyRule) *Engine {
	engine := NewEngine()
	for i := range rules {
		// Mock compiling routing definitions into trie path blocks
		path := "sni/dst_ip/" + rules[i].PiOld
		engine.Insert(path, &rules[i])
	}
	return engine
}
