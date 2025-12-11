#!/usr/bin/env python3
"""Live Organism Mutation Viewer: Shows Δgene, ΔΛ, ΔΓ, ΔW₂"""
import json, sys
from pathlib import Path

def view_mutation(before_state: dict, after_state: dict):
    print("\n╔═══════════════════════════════════════╗")
    print("║  ORGANISM MUTATION ANALYSIS          ║")
    print("╚═══════════════════════════════════════╝")
    
    delta_lambda = after_state.get('lambda', 0) - before_state.get('lambda', 0)
    delta_gamma = after_state.get('gamma', 0) - before_state.get('gamma', 0)
    
    print(f"\nΔΛ (coherence):   {delta_lambda:+.4f}")
    print(f"ΔΓ (decoherence): {delta_gamma:+.4f}")
    print(f"Δgenes:           {len(after_state.get('agents', [])) - len(before_state.get('agents', []))}")
    
    if delta_lambda > 0 and delta_gamma < 0:
        print("\n✅ BENEFICIAL MUTATION (Λ↑ Γ↓)")
    elif delta_lambda < 0 or delta_gamma > 0:
        print("\n⚠️  HARMFUL MUTATION")
    else:
        print("\n➡️  NEUTRAL MUTATION")

if __name__ == "__main__":
    state_file = Path.home() / ".dnalang-mission-control/state/bifurcated_aiden_state.json"
    if state_file.exists():
        with open(state_file) as f:
            state = json.load(f)
        view_mutation({'lambda': 0.869, 'gamma': 0.131, 'agents': []}, 
                     state['aiden_plus'])
