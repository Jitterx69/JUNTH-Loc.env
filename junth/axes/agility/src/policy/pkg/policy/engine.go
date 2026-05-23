package policy

import (
	"context"
	"strings"
)

// //! POLICY_EVAL: O(|R|·log|C|) Patricia trie
type TrieNode struct {
	Children map[string]*TrieNode
	IsEnd    bool
	Rule     *PolicyRule
}

type Engine struct {
	Root *TrieNode
}

func NewEngine() *Engine {
	return &Engine{
		Root: &TrieNode{Children: make(map[string]*TrieNode)},
	}
}

func (e *Engine) Insert(path string, rule *PolicyRule) {
	parts := strings.Split(path, "/")
	curr := e.Root
	for _, p := range parts {
		if p == "" {
			continue
		}
		if _, ok := curr.Children[p]; !ok {
			curr.Children[p] = &TrieNode{Children: make(map[string]*TrieNode)}
		}
		curr = curr.Children[p]
	}
	curr.IsEnd = true
	curr.Rule = rule
}

func (e *Engine) Evaluate(ctx context.Context, connPath string) *PolicyAction {
	// O(|R|*log|C|) longest prefix match traversal
	parts := strings.Split(connPath, "/")
	curr := e.Root
	var lastMatchedRule *PolicyRule

	for _, p := range parts {
		if p == "" {
			continue
		}
		next, ok := curr.Children[p]
		if !ok {
			break
		}
		curr = next
		if curr.IsEnd {
			lastMatchedRule = curr.Rule
		}
	}

	if lastMatchedRule != nil {
		return &PolicyAction{Allow: true, RouteTo: lastMatchedRule.PiNew}
	}
	return &PolicyAction{Allow: false}
}
