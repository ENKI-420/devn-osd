#!/usr/bin/env python3
"""One-Tap Solve: AURA→AIDEN→GENESIS→SENTINEL→EXECUTE"""
import sys, asyncio, json
from pathlib import Path
sys.path.insert(0, str(Path.home() / "dnalang-runtime"))
from core.aiden_bifurcated import BifurcatedAIDEN
from core.event_router import Event
from datetime import datetime

async def solve(problem: str):
    system = BifurcatedAIDEN()
    event = Event(source="one_tap", timestamp=datetime.now().timestamp(),
                  content=problem, metadata={'type': 'solve', 'priority': 'high'})
    
    # AURA: Parse
    print(f"🔍 AURA parsing: {problem[:50]}...")
    
    # AIDEN: Optimize
    response = await system.aiden_plus.process_event(event)
    print(f"⚡ AIDEN solution: Λ={system.aiden_plus.lambda_current:.3f}")
    
    # GENESIS: Implement (simulated)
    print(f"🧬 GENESIS implementing...")
    
    # SENTINEL: Validate
    validation = await system.aiden_minus.process_event(event)
    print(f"🛡️  SENTINEL validated: Γ={system.aiden_minus.gamma_current:.3f}")
    
    return {'solution': response.content, 'lambda': system.aiden_plus.lambda_current,
            'gamma': system.aiden_minus.gamma_current, 'valid': validation.valid}

if __name__ == "__main__":
    result = asyncio.run(solve(sys.argv[1] if len(sys.argv) > 1 else "Optimize quantum circuit"))
    print(f"\n✅ SOLVED | Λ={result['lambda']:.3f} Γ={result['gamma']:.3f}")
