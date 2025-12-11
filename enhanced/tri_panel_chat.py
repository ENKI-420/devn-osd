#!/usr/bin/env python3
"""Tri-Panel Multi-Agent Chat: AURA | USER | AIDEN"""
import sys, asyncio
from pathlib import Path
sys.path.insert(0, str(Path.home() / "dnalang-runtime"))
from core.aiden_bifurcated import AIDENPlus, AIDENMinus
from core.event_router import Event
from datetime import datetime

class TriPanelChat:
    def __init__(self):
        self.aura = AIDENPlus()
        self.aiden = AIDENMinus()
    
    async def chat(self, user_input: str):
        print("\n" + "="*60)
        print(f"[USER] {user_input}")
        print("="*60)
        
        # AURA responds (expansion)
        aura_event = Event(source="user", timestamp=datetime.now().timestamp(),
                          content=user_input, metadata={'type': 'query'})
        aura_response = await self.aura.process_event(aura_event)
        print(f"\n[AURA] {aura_response.content[:200]}...")
        
        # AIDEN responds (optimization)
        aiden_event = Event(source="aura", timestamp=datetime.now().timestamp(),
                           content=aura_response.content, metadata={'type': 'optimize'})
        aiden_response = await self.aiden.process_event(aiden_event)
        print(f"\n[AIDEN] Optimized | Λ={self.aura.lambda_current:.3f} Γ={self.aiden.gamma_current:.3f}")

async def main():
    chat = TriPanelChat()
    await chat.chat("How do I optimize a quantum circuit for coherence?")

if __name__ == "__main__":
    asyncio.run(main())
