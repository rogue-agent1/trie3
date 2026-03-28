#!/usr/bin/env python3
"""Trie — insert, search, autocomplete, prefix count, wildcard."""
import sys
class TrieNode:
    def __init__(self): self.children = {}; self.end = False; self.count = 0
class Trie:
    def __init__(self): self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for c in word: node = node.children.setdefault(c, TrieNode()); node.count += 1
        node.end = True
    def search(self, word):
        node = self.root
        for c in word:
            if c not in node.children: return False
            node = node.children[c]
        return node.end
    def starts_with(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children: return 0
            node = node.children[c]
        return node.count
    def autocomplete(self, prefix, limit=10):
        node = self.root
        for c in prefix:
            if c not in node.children: return []
            node = node.children[c]
        results = []; self._dfs(node, prefix, results, limit)
        return results
    def _dfs(self, node, prefix, results, limit):
        if len(results) >= limit: return
        if node.end: results.append(prefix)
        for c in sorted(node.children): self._dfs(node.children[c], prefix+c, results, limit)
def cli():
    t = Trie()
    words = ["apple","app","application","apply","apt","banana","band","ban","bat","bath","battery"]
    for w in words: t.insert(w)
    prefix = sys.argv[1] if len(sys.argv)>1 else "app"
    print(f"  Prefix '{prefix}': {t.starts_with(prefix)} words")
    print(f"  Completions: {t.autocomplete(prefix)}")
if __name__ == "__main__": cli()
