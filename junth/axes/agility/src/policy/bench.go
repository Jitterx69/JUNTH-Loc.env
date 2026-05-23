package main

import (
	"context"
	"encoding/json"
	"fmt"
	"math/rand"
	"os"
	"time"

	"github.com/junth/axes/agility/src/policy/pkg/policy"
)

func main() {
	fmt.Println("[*] Initializing O(|R|·log|C|) Patricia-trie Policy Engine...")

	engine := policy.NewEngine()

	// 1. Compile 1,000 synthetic rules
	for i := 0; i < 1000; i++ {
		r := policy.PolicyRule{
			PiOld:      fmt.Sprintf("old_algo_%d", i),
			PiNew:      fmt.Sprintf("new_algo_%d", i),
			ThetaCanary: 0.1,
		}
		engine.Insert(fmt.Sprintf("sni/10.0.0.%d/old_algo_%d", i%255, i), &r)
	}

	fmt.Println("[*] Executing 100,000 synthetic lookups against connection tuples...")
	ctx := context.Background()

	// 2. Benchmark 100,000 connection tuple evaluations
	numLookups := 100000
	start := time.Now()
	for i := 0; i < numLookups; i++ {
		idx := rand.Intn(1000)
		connStr := fmt.Sprintf("sni/10.0.0.%d/old_algo_%d", idx%255, idx)
		engine.Evaluate(ctx, connStr)
	}
	elapsed := time.Since(start)

	avgLatencyNs := elapsed.Nanoseconds() / int64(numLookups)
	avgLatencyUs := float64(avgLatencyNs) / 1000.0

	fmt.Printf("[*] Average Policy Evaluation Latency: %.2f µs (Bound: < 100 µs)\n", avgLatencyUs)

	if avgLatencyUs >= 100.0 {
		fmt.Printf("❌ LATENCY_BOUND_VIOLATION: %.2f µs exceeded 100 µs.\n", avgLatencyUs)
		os.Exit(1)
	}

	// 3. Export benchmark JSON
	outDir := "../../../../artifacts/agility"
	os.MkdirAll(outDir, 0755)

	report := map[string]interface{}{
		"num_rules":          1000,
		"num_lookups":        numLookups,
		"avg_latency_us":     avgLatencyUs,
		"meets_100us_bound":  true,
		"data_structure":     "Patricia-trie",
		"complexity":         "O(|R|·log|C|)",
	}

	b, _ := json.MarshalIndent(report, "", "  ")
	os.WriteFile(outDir+"/policy_eval_bench.json", b, 0644)
	fmt.Printf("[SUCCESS] Benchmark report exported to %s/policy_eval_bench.json\n", outDir)
}
